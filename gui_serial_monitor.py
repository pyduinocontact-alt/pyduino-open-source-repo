"""
PyDuino IDE - Graphical Serial Monitor
Comprehensive GUI-based serial monitor with multiple visualization modes
"""

import sys
import serial
import serial.tools.list_ports
import json
import csv
import datetime
import re
from collections import deque
from PyQt5.QtWidgets import (
    QDialog, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QComboBox, QLineEdit, QTextEdit, QTabWidget, QScrollArea,
    QGridLayout, QGroupBox, QCheckBox, QSpinBox, QFileDialog,
    QMessageBox, QSplitter, QFrame, QProgressBar
)
from PyQt5.QtCore import Qt, QThread, pyqtSignal, QTimer
from PyQt5.QtGui import QColor, QPainter, QFont, QPen, QBrush, QLinearGradient
from PyQt5.QtChart import QChart, QChartView, QLineSeries, QValueAxis, QBarSeries, QBarSet


class SerialReaderThread(QThread):
    """Background thread for reading serial data"""
    data_received = pyqtSignal(str)
    error_occurred = pyqtSignal(str)
    status_changed = pyqtSignal(str)
    
    def __init__(self, port, baud):
        super().__init__()
        self.port = port
        self.baud = baud
        self._running = False
        self._serial = None
    
    def run(self):
        try:
            self._serial = serial.Serial(self.port, self.baud, timeout=0.5)
            self._running = True
            self.status_changed.emit("Connected")
            
            while self._running:
                try:
                    if self._serial.in_waiting > 0:
                        line = self._serial.readline().decode('utf-8', errors='replace').strip()
                        if line:
                            self.data_received.emit(line)
                except Exception as e:
                    self.error_occurred.emit(f"Read error: {str(e)}")
                    break
                    
        except Exception as e:
            self.error_occurred.emit(f"Connection error: {str(e)}")
        finally:
            self.cleanup()
    
    def stop(self):
        self._running = False
    
    def cleanup(self):
        if self._serial and self._serial.is_open:
            try:
                self._serial.close()
            except:
                pass
        self.status_changed.emit("Disconnected")
    
    def send_data(self, data):
        """Send data to Arduino"""
        if self._serial and self._serial.is_open:
            try:
                self._serial.write(f"{data}\n".encode())
                return True
            except Exception as e:
                self.error_occurred.emit(f"Send error: {str(e)}")
                return False
        return False


class GaugeWidget(QWidget):
    """Circular gauge for displaying analog values"""
    def __init__(self, title="Gauge", min_val=0, max_val=100, unit="", parent=None):
        super().__init__(parent)
        self.title = title
        self.min_val = min_val
        self.max_val = max_val
        self.unit = unit
        self.value = 0
        self.setMinimumSize(200, 200)
        
    def setValue(self, value):
        try:
            self.value = float(value)
            self.update()
        except:
            pass
    
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Get widget dimensions
        width = self.width()
        height = self.height()
        side = min(width, height)
        
        # Calculate center and radius
        center_x = width // 2
        center_y = height // 2
        radius = (side - 40) // 2
        
        # Draw background circle
        painter.setPen(QPen(QColor(60, 60, 60), 8))
        painter.setBrush(QBrush(QColor(30, 30, 30)))
        painter.drawEllipse(center_x - radius, center_y - radius, radius * 2, radius * 2)
        
        # Draw arc showing value
        range_val = self.max_val - self.min_val
        if range_val > 0:
            angle = int(((self.value - self.min_val) / range_val) * 270)
            angle = max(0, min(270, angle))
            
            # Gradient for arc
            gradient = QLinearGradient(center_x - radius, center_y, center_x + radius, center_y)
            gradient.setColorAt(0, QColor(102, 126, 234))
            gradient.setColorAt(1, QColor(118, 75, 162))
            
            painter.setPen(QPen(QBrush(gradient), 12, Qt.SolidLine, Qt.RoundCap))
            painter.drawArc(center_x - radius, center_y - radius, radius * 2, radius * 2, 
                          135 * 16, -angle * 16)
        
        # Draw value text
        painter.setPen(QColor(255, 255, 255))
        painter.setFont(QFont("Arial", 24, QFont.Bold))
        value_text = f"{self.value:.1f}"
        painter.drawText(0, center_y - 10, width, 40, Qt.AlignCenter, value_text)
        
        # Draw unit
        painter.setFont(QFont("Arial", 12))
        painter.setPen(QColor(180, 180, 180))
        painter.drawText(0, center_y + 20, width, 30, Qt.AlignCenter, self.unit)
        
        # Draw title
        painter.setFont(QFont("Arial", 10, QFont.Bold))
        painter.setPen(QColor(102, 126, 234))
        painter.drawText(0, 10, width, 20, Qt.AlignCenter, self.title)


class LEDIndicator(QWidget):
    """LED indicator for digital pins"""
    def __init__(self, title="LED", parent=None):
        super().__init__(parent)
        self.title = title
        self.state = False
        self.setFixedSize(80, 100)
    
    def setState(self, state):
        if isinstance(state, str):
            state = state.lower() in ['1', 'true', 'high', 'on']
        self.state = bool(state)
        self.update()
    
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Draw LED circle
        if self.state:
            gradient = QLinearGradient(20, 20, 60, 60)
            gradient.setColorAt(0, QColor(0, 255, 100))
            gradient.setColorAt(1, QColor(0, 200, 80))
            painter.setBrush(QBrush(gradient))
            painter.setPen(QPen(QColor(0, 255, 100), 3))
        else:
            painter.setBrush(QBrush(QColor(60, 60, 60)))
            painter.setPen(QPen(QColor(100, 100, 100), 3))
        
        painter.drawEllipse(15, 25, 50, 50)
        
        # Draw title
        painter.setPen(QColor(200, 200, 200))
        painter.setFont(QFont("Arial", 9, QFont.Bold))
        painter.drawText(0, 5, 80, 20, Qt.AlignCenter, self.title)
        
        # Draw state text
        painter.setFont(QFont("Arial", 8))
        state_text = "ON" if self.state else "OFF"
        painter.drawText(0, 80, 80, 15, Qt.AlignCenter, state_text)


class ImageWidget(QWidget):
    """Widget that displays AI-generated images based on serial data"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_text = ""
        self.image_pixmap = None
        self.loading = False
        self.setMinimumSize(400, 400)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        
        # Title
        self.title_label = QLabel("AI Image Visualization")
        self.title_label.setStyleSheet("font-size: 16px; font-weight: bold; color: #667EEA;")
        self.title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.title_label)
        
        # Image display area
        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setStyleSheet("""
            QLabel {
                background: #0F0F23;
                border: 2px solid rgba(102, 126, 234, 0.3);
                border-radius: 10px;
                padding: 20px;
            }
        """)
        self.image_label.setText("Waiting for data...")
        self.image_label.setMinimumSize(350, 350)
        layout.addWidget(self.image_label)
        
        # Status label
        self.status_label = QLabel("Ready")
        self.status_label.setStyleSheet("color: #B0B0B0; font-size: 11px;")
        self.status_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.status_label)
    
    def update_image(self, text):
        """Generate and display image based on text"""
        if self.loading:
            return
        
        self.current_text = text
        self.loading = True
        self.status_label.setText("🎨 Generating image...")
        self.image_label.setText("Loading...")
        
        # Create image URL from pollinations.ai
        # Clean and encode the text
        import urllib.parse
        clean_text = text.strip()
        encoded_text = urllib.parse.quote(clean_text)
        
        # Generate image URL
        image_url = f"https://image.pollinations.ai/prompt/{encoded_text}?width=512&height=512&nologo=true"
        
        # Download image in thread
        from PyQt5.QtCore import QThread, pyqtSignal
        from PyQt5.QtGui import QPixmap
        from PyQt5.QtNetwork import QNetworkAccessManager, QNetworkRequest
        
        class ImageDownloader(QThread):
            finished = pyqtSignal(object)  # QPixmap or None
            error = pyqtSignal(str)
            
            def __init__(self, url):
                super().__init__()
                self.url = url
            
            def run(self):
                try:
                    import urllib.request
                    import io
                    from PyQt5.QtGui import QPixmap, QImage
                    
                    # Download image
                    with urllib.request.urlopen(self.url, timeout=30) as response:
                        image_data = response.read()
                    
                    # Load into QPixmap
                    pixmap = QPixmap()
                    if pixmap.loadFromData(image_data):
                        self.finished.emit(pixmap)
                    else:
                        self.error.emit("Failed to load image data")
                        
                except Exception as e:
                    self.error.emit(str(e))
        
        self.downloader = ImageDownloader(image_url)
        self.downloader.finished.connect(self.on_image_loaded)
        self.downloader.error.connect(self.on_image_error)
        self.downloader.start()
    
    def on_image_loaded(self, pixmap):
        """Handle successful image download"""
        self.loading = False
        self.image_pixmap = pixmap
        
        # Scale to fit label
        scaled = pixmap.scaled(
            self.image_label.size(),
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )
        self.image_label.setPixmap(scaled)
        self.status_label.setText(f"✅ Showing: {self.current_text}")
    
    def on_image_error(self, error):
        """Handle image download error"""
        self.loading = False
        self.image_label.setText(f"❌ Error loading image:\n{error}")
        self.status_label.setText("Error")
    
    def resizeEvent(self, event):
        """Handle resize to rescale image"""
        super().resizeEvent(event)
        if self.image_pixmap:
            scaled = self.image_pixmap.scaled(
                self.image_label.size(),
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
            self.image_label.setPixmap(scaled)


class DataParser:
    """Intelligent data parser that auto-detects format"""
    
    @staticmethod
    def parse(data_line):
        """
        Parse incoming data and return dict of {key: value}
        Supports multiple formats:
        - JSON: {"temp": 25.5, "humidity": 60}
        - CSV: temp,humidity,light\n25.5,60,800 (with header)
        - Key-Value: temp:25.5 humidity:60
        - Simple: 25.5 (returns as "value": 25.5)
        """
        data_line = data_line.strip()
        
        # Try JSON
        if data_line.startswith('{'):
            try:
                return json.loads(data_line)
            except:
                pass
        
        # Try key:value pairs
        if ':' in data_line:
            result = {}
            pairs = re.findall(r'(\w+):([0-9.+-]+)', data_line)
            for key, val in pairs:
                try:
                    result[key] = float(val)
                except:
                    result[key] = val
            if result:
                return result
        
        # Try CSV (comma or space separated)
        if ',' in data_line or ' ' in data_line:
            parts = re.split(r'[,\s]+', data_line)
            result = {}
            for i, part in enumerate(parts):
                try:
                    result[f"value_{i}"] = float(part)
                except:
                    result[f"value_{i}"] = part
            return result
        
        # Single value
        try:
            return {"value": float(data_line)}
        except:
            return {"raw": data_line}


class ChartWidget(QWidget):
    """Real-time line chart for plotting data"""
    def __init__(self, title="Chart", max_points=100, parent=None):
        super().__init__(parent)
        self.title = title
        self.max_points = max_points
        self.data_series = {}  # {key: QLineSeries}
        self.data_buffers = {}  # {key: deque}
        self.colors = [
            QColor(102, 126, 234),
            QColor(255, 107, 107),
            QColor(76, 175, 80),
            QColor(255, 152, 0),
            QColor(156, 39, 176),
            QColor(0, 188, 212)
        ]
        
        self.setup_chart()
    
    def setup_chart(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        
        self.chart = QChart()
        self.chart.setTitle(self.title)
        self.chart.setAnimationOptions(QChart.NoAnimation)
        self.chart.setTheme(QChart.ChartThemeDark)
        
        # Axes
        self.axis_x = QValueAxis()
        self.axis_x.setRange(0, self.max_points)
        self.axis_x.setLabelFormat("%d")
        self.axis_x.setTitleText("Time")
        
        self.axis_y = QValueAxis()
        self.axis_y.setRange(0, 100)
        self.axis_y.setTitleText("Value")
        
        self.chart.addAxis(self.axis_x, Qt.AlignBottom)
        self.chart.addAxis(self.axis_y, Qt.AlignLeft)
        
        self.chart_view = QChartView(self.chart)
        self.chart_view.setRenderHint(QPainter.Antialiasing)
        layout.addWidget(self.chart_view)
    
    def add_data_point(self, key, value):
        """Add a data point for a specific key"""
        try:
            value = float(value)
        except:
            return
        
        # Create series if needed
        if key not in self.data_series:
            series = QLineSeries()
            series.setName(key)
            color = self.colors[len(self.data_series) % len(self.colors)]
            series.setColor(color)
            
            self.data_series[key] = series
            self.data_buffers[key] = deque(maxlen=self.max_points)
            
            self.chart.addSeries(series)
            series.attachAxis(self.axis_x)
            series.attachAxis(self.axis_y)
        
        # Add point
        buffer = self.data_buffers[key]
        buffer.append(value)
        
        # Update series
        series = self.data_series[key]
        series.clear()
        for i, val in enumerate(buffer):
            series.append(i, val)
        
        # Auto-scale Y axis
        self.auto_scale_y()
    
    def auto_scale_y(self):
        """Auto-scale Y axis based on data"""
        if not self.data_buffers:
            return
        
        all_values = []
        for buffer in self.data_buffers.values():
            all_values.extend(buffer)
        
        if all_values:
            min_val = min(all_values)
            max_val = max(all_values)
            margin = (max_val - min_val) * 0.1 or 1
            self.axis_y.setRange(min_val - margin, max_val + margin)
    
    def clear(self):
        """Clear all data"""
        for series in self.data_series.values():
            series.clear()
        self.data_buffers.clear()


class GraphicalSerialMonitor(QDialog):
    """Main graphical serial monitor dialog"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("🎨 Graphical Serial Monitor")
        self.setGeometry(100, 100, 1200, 800)
        self.setWindowFlags(Qt.Window)
        
        self.serial_thread = None
        self.widgets = {}  # Store custom widgets
        self.data_log = []  # For data logging
        
        self.apply_styles()
        self.setup_ui()
    
    def apply_styles(self):
        self.setStyleSheet("""
            QDialog {
                background: #1A1A2E;
            }
            QLabel {
                color: #E0E0E0;
                font-size: 13px;
            }
            QLineEdit, QComboBox, QSpinBox {
                background: rgba(102, 126, 234, 0.1);
                color: white;
                border: 2px solid rgba(102, 126, 234, 0.3);
                border-radius: 6px;
                padding: 6px;
                font-size: 12px;
            }
            QLineEdit:focus, QComboBox:focus, QSpinBox:focus {
                border-color: #667EEA;
            }
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #667EEA, stop:1 #764BA2);
                color: white;
                border: none;
                border-radius: 6px;
                padding: 8px 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #5568D3, stop:1 #653A8E);
            }
            QPushButton:disabled {
                background: #555555;
                color: #888888;
            }
            QTabWidget::pane {
                border: 2px solid rgba(102, 126, 234, 0.3);
                border-radius: 8px;
                background: #0F0F23;
            }
            QTabBar::tab {
                background: rgba(102, 126, 234, 0.1);
                color: #E0E0E0;
                padding: 10px 20px;
                margin: 2px;
                border-radius: 6px;
            }
            QTabBar::tab:selected {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #667EEA, stop:1 #764BA2);
            }
            QTextEdit {
                background: #0F0F23;
                color: #00ff88;
                border: 2px solid rgba(102, 126, 234, 0.3);
                border-radius: 6px;
                font-family: 'Consolas', monospace;
            }
            QGroupBox {
                border: 2px solid rgba(102, 126, 234, 0.3);
                border-radius: 8px;
                margin-top: 10px;
                font-weight: bold;
                color: #667EEA;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                padding: 0 5px;
            }
        """)
    
    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(10)
        
        # Header
        header = QLabel("🎨 Graphical Serial Monitor - Multi-Mode Visualization")
        header.setStyleSheet("font-size: 18px; font-weight: bold; color: #667EEA; padding: 10px;")
        main_layout.addWidget(header)
        
        # Connection controls
        conn_group = QGroupBox("Connection Settings")
        conn_layout = QHBoxLayout()
        
        conn_layout.addWidget(QLabel("Port:"))
        self.port_combo = QComboBox()
        self.refresh_ports()
        conn_layout.addWidget(self.port_combo)
        
        refresh_btn = QPushButton("🔄")
        refresh_btn.setFixedWidth(40)
        refresh_btn.clicked.connect(self.refresh_ports)
        conn_layout.addWidget(refresh_btn)
        
        conn_layout.addWidget(QLabel("Baud:"))
        self.baud_combo = QComboBox()
        for baud in [9600, 19200, 38400, 57600, 115200, 230400, 460800]:
            self.baud_combo.addItem(str(baud))
        self.baud_combo.setCurrentText("115200")
        conn_layout.addWidget(self.baud_combo)
        
        self.connect_btn = QPushButton("Connect")
        self.connect_btn.clicked.connect(self.toggle_connection)
        conn_layout.addWidget(self.connect_btn)
        
        self.status_label = QLabel("Status: Disconnected")
        self.status_label.setStyleSheet("color: #FF6B6B;")
        conn_layout.addWidget(self.status_label)
        
        conn_layout.addStretch()
        conn_group.setLayout(conn_layout)
        main_layout.addWidget(conn_group)
        
        # Main content with tabs
        self.tabs = QTabWidget()
        
        # Tab 1: Live Charts
        self.charts_tab = QWidget()
        charts_layout = QVBoxLayout(self.charts_tab)
        self.chart_widget = ChartWidget("Real-time Data", max_points=100)
        charts_layout.addWidget(self.chart_widget)
        self.tabs.addTab(self.charts_tab, "📈 Live Charts")
        
        # Tab 2: Gauges & LEDs
        self.gauges_tab = QWidget()
        gauges_layout = QVBoxLayout(self.gauges_tab)
        
        # Scrollable area for gauges
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll_widget = QWidget()
        self.gauges_grid = QGridLayout(scroll_widget)
        scroll.setWidget(scroll_widget)
        gauges_layout.addWidget(scroll)
        
        self.tabs.addTab(self.gauges_tab, "🎯 Gauges & LEDs")
        
        # Tab 3: AI Image Visualization
        self.image_tab = QWidget()
        image_layout = QVBoxLayout(self.image_tab)
        
        # Image widget
        self.image_widget = ImageWidget()
        image_layout.addWidget(self.image_widget)
        
        # Image controls
        image_controls = QGroupBox("Image Generation Settings")
        image_controls_layout = QGridLayout()
        
        image_controls_layout.addWidget(QLabel("Custom Prompt:"), 0, 0)
        self.custom_prompt_input = QLineEdit()
        self.custom_prompt_input.setPlaceholderText("Or type custom prompt (e.g., 'futuristic robot, neon lights')")
        image_controls_layout.addWidget(self.custom_prompt_input, 0, 1)
        
        generate_custom_btn = QPushButton("🎨 Generate Custom Image")
        generate_custom_btn.clicked.connect(self.generate_custom_image)
        image_controls_layout.addWidget(generate_custom_btn, 1, 0, 1, 2)
        
        image_controls_layout.addWidget(QLabel("Auto-generate images:"), 2, 0)
        self.auto_image_check = QCheckBox("Enabled")
        self.auto_image_check.setChecked(False)
        self.auto_image_check.setToolTip("Automatically generate images when serial data contains keywords")
        image_controls_layout.addWidget(self.auto_image_check, 2, 1)
        
        image_controls_layout.addWidget(QLabel("Image keywords (comma-separated):"), 3, 0)
        self.image_keywords_input = QLineEdit()
        self.image_keywords_input.setText("led,light,status,display,show")
        self.image_keywords_input.setToolTip("Generate images when these words appear in serial data")
        image_controls_layout.addWidget(self.image_keywords_input, 3, 1)
        
        # Preset prompts
        preset_group = QGroupBox("Quick Presets")
        preset_layout = QHBoxLayout()
        
        presets = [
            ("💡 LED ON", "bright glowing LED light bulb, illuminated, green glow"),
            ("🔴 LED OFF", "dark LED light bulb, turned off, dim"),
            ("🌡️ Temperature", "digital thermometer showing temperature reading"),
            ("💧 Humidity", "water droplets, humidity sensor, moisture"),
            ("📡 Sensor", "electronic sensor, circuit board, technology"),
            ("✅ Success", "green checkmark, success indicator, positive"),
            ("❌ Error", "red X mark, error indicator, warning sign")
        ]
        
        for label, prompt in presets:
            btn = QPushButton(label)
            btn.clicked.connect(lambda checked, p=prompt: self.image_widget.update_image(p))
            preset_layout.addWidget(btn)
        
        preset_group.setLayout(preset_layout)
        image_controls_layout.addWidget(preset_group, 4, 0, 1, 2)
        
        image_controls.setLayout(image_controls_layout)
        image_layout.addWidget(image_controls)
        
        self.tabs.addTab(self.image_tab, "🖼️ AI Images")
        
        # Tab 4: Raw Data (previously Tab 3)
        self.raw_tab = QWidget()
        raw_layout = QVBoxLayout(self.raw_tab)
        
        self.raw_text = QTextEdit()
        self.raw_text.setReadOnly(True)
        raw_layout.addWidget(self.raw_text)
        
        raw_controls = QHBoxLayout()
        clear_btn = QPushButton("Clear")
        clear_btn.clicked.connect(self.raw_text.clear)
        raw_controls.addWidget(clear_btn)
        
        save_btn = QPushButton("💾 Save Log")
        save_btn.clicked.connect(self.save_log)
        raw_controls.addWidget(save_btn)
        
        raw_controls.addStretch()
        raw_layout.addLayout(raw_controls)
        
        self.tabs.addTab(self.raw_tab, "📝 Raw Data")
        
        # Tab 5: Configuration (previously Tab 4)
        self.config_tab = QWidget()
        config_layout = QVBoxLayout(self.config_tab)
        
        # Widget configuration
        widget_config = QGroupBox("Widget Configuration")
        widget_layout = QGridLayout()
        
        widget_layout.addWidget(QLabel("Auto-create widgets from data keys:"), 0, 0)
        self.auto_widgets_check = QCheckBox("Enabled")
        self.auto_widgets_check.setChecked(True)
        widget_layout.addWidget(self.auto_widgets_check, 0, 1)
        
        widget_layout.addWidget(QLabel("Chart buffer size:"), 1, 0)
        self.buffer_spin = QSpinBox()
        self.buffer_spin.setRange(10, 1000)
        self.buffer_spin.setValue(100)
        widget_layout.addWidget(self.buffer_spin, 1, 1)
        
        widget_layout.addWidget(QLabel("Update interval (ms):"), 2, 0)
        self.update_spin = QSpinBox()
        self.update_spin.setRange(10, 5000)
        self.update_spin.setValue(100)
        widget_layout.addWidget(self.update_spin, 2, 1)
        
        widget_config.setLayout(widget_layout)
        config_layout.addWidget(widget_config)
        
        # Manual widget creator
        manual_widget = QGroupBox("Manual Widget Creation")
        manual_layout = QGridLayout()
        
        manual_layout.addWidget(QLabel("Data Key:"), 0, 0)
        self.key_input = QLineEdit()
        self.key_input.setPlaceholderText("e.g., temperature")
        manual_layout.addWidget(self.key_input, 0, 1)
        
        manual_layout.addWidget(QLabel("Widget Type:"), 1, 0)
        self.widget_type_combo = QComboBox()
        self.widget_type_combo.addItems(["Gauge", "LED", "Chart Line"])
        manual_layout.addWidget(self.widget_type_combo, 1, 1)
        
        manual_layout.addWidget(QLabel("Min Value:"), 2, 0)
        self.min_spin = QSpinBox()
        self.min_spin.setRange(-1000, 1000)
        self.min_spin.setValue(0)
        manual_layout.addWidget(self.min_spin, 2, 1)
        
        manual_layout.addWidget(QLabel("Max Value:"), 3, 0)
        self.max_spin = QSpinBox()
        self.max_spin.setRange(-1000, 10000)
        self.max_spin.setValue(100)
        manual_layout.addWidget(self.max_spin, 3, 1)
        
        manual_layout.addWidget(QLabel("Unit:"), 4, 0)
        self.unit_input = QLineEdit()
        self.unit_input.setPlaceholderText("e.g., °C")
        manual_layout.addWidget(self.unit_input, 4, 1)
        
        create_widget_btn = QPushButton("Create Widget")
        create_widget_btn.clicked.connect(self.create_manual_widget)
        manual_layout.addWidget(create_widget_btn, 5, 0, 1, 2)
        
        manual_widget.setLayout(manual_layout)
        config_layout.addWidget(manual_widget)
        
        config_layout.addStretch()
        self.tabs.addTab(self.config_tab, "⚙️ Configuration")
        
        main_layout.addWidget(self.tabs)
        
        # Send controls
        send_group = QGroupBox("Send Data to Arduino")
        send_layout = QHBoxLayout()
        
        self.send_input = QLineEdit()
        self.send_input.setPlaceholderText("Type command to send...")
        self.send_input.returnPressed.connect(self.send_data)
        send_layout.addWidget(self.send_input)
        
        send_btn = QPushButton("Send")
        send_btn.clicked.connect(self.send_data)
        send_layout.addWidget(send_btn)
        
        send_group.setLayout(send_layout)
        main_layout.addWidget(send_group)
    
    def refresh_ports(self):
        current = self.port_combo.currentText()
        self.port_combo.clear()
        
        ports = [p.device for p in serial.tools.list_ports.comports()]
        if ports:
            self.port_combo.addItems(ports)
            if current in ports:
                self.port_combo.setCurrentText(current)
        else:
            self.port_combo.addItem("(No ports found)")
    
    def toggle_connection(self):
        if self.serial_thread and self.serial_thread.isRunning():
            self.disconnect_serial()
        else:
            self.connect_serial()
    
    def connect_serial(self):
        port = self.port_combo.currentText()
        if not port or port.startswith("(No"):
            QMessageBox.warning(self, "Error", "Please select a valid port")
            return
        
        try:
            baud = int(self.baud_combo.currentText())
        except:
            baud = 115200
        
        self.serial_thread = SerialReaderThread(port, baud)
        self.serial_thread.data_received.connect(self.on_data_received)
        self.serial_thread.error_occurred.connect(self.on_error)
        self.serial_thread.status_changed.connect(self.on_status_changed)
        self.serial_thread.start()
        
        self.connect_btn.setText("Disconnect")
        self.status_label.setText("Status: Connecting...")
        self.status_label.setStyleSheet("color: #FFA500;")
    
    def disconnect_serial(self):
        if self.serial_thread:
            self.serial_thread.stop()
            self.serial_thread.wait(1000)
            self.serial_thread = None
        
        self.connect_btn.setText("Connect")
        self.status_label.setText("Status: Disconnected")
        self.status_label.setStyleSheet("color: #FF6B6B;")
    
    def on_data_received(self, data):
        # Add to raw log
        timestamp = datetime.datetime.now().strftime("%H:%M:%S.%f")[:-3]
        self.raw_text.append(f"[{timestamp}] {data}")
        
        # Scroll to bottom
        scrollbar = self.raw_text.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())
        
        # Parse data
        parsed = DataParser.parse(data)
        
        # Log for export
        self.data_log.append({
            "timestamp": timestamp,
            "raw": data,
            "parsed": parsed
        })
        
        # Check for image keywords and auto-generate
        if self.auto_image_check.isChecked():
            keywords = [k.strip().lower() for k in self.image_keywords_input.text().split(',')]
            data_lower = data.lower()
            
            for keyword in keywords:
                if keyword in data_lower:
                    # Generate image based on the data
                    self.generate_image_from_data(data)
                    break
        
        # Update visualizations
        if parsed:
            for key, value in parsed.items():
                # Update chart
                self.chart_widget.add_data_point(key, value)
                
                # Auto-create or update widgets
                if self.auto_widgets_check.isChecked():
                    self.auto_create_widget(key, value)
    
    def auto_create_widget(self, key, value):
        """Automatically create widget for new data key"""
        if key in self.widgets:
            # Update existing widget
            widget = self.widgets[key]
            if isinstance(widget, GaugeWidget):
                widget.setValue(value)
            elif isinstance(widget, LEDIndicator):
                widget.setState(value)
        else:
            # Determine widget type based on value
            try:
                num_val = float(value)
                # Create gauge for numeric values
                gauge = GaugeWidget(title=key, min_val=0, max_val=100, unit="")
                gauge.setValue(num_val)
                
                # Add to grid
                row = len(self.widgets) // 3
                col = len(self.widgets) % 3
                self.gauges_grid.addWidget(gauge, row, col)
                
                self.widgets[key] = gauge
            except:
                # Create LED for boolean/string values
                led = LEDIndicator(title=key)
                led.setState(value)
                
                row = len(self.widgets) // 3
                col = len(self.widgets) % 3
                self.gauges_grid.addWidget(led, row, col)
                
                self.widgets[key] = led
    
    def create_manual_widget(self):
        """Manually create a widget"""
        key = self.key_input.text().strip()
        if not key:
            QMessageBox.warning(self, "Error", "Please enter a data key")
            return
        
        widget_type = self.widget_type_combo.currentText()
        
        if widget_type == "Gauge":
            gauge = GaugeWidget(
                title=key,
                min_val=self.min_spin.value(),
                max_val=self.max_spin.value(),
                unit=self.unit_input.text()
            )
            row = len(self.widgets) // 3
            col = len(self.widgets) % 3
            self.gauges_grid.addWidget(gauge, row, col)
            self.widgets[key] = gauge
            
        elif widget_type == "LED":
            led = LEDIndicator(title=key)
            row = len(self.widgets) // 3
            col = len(self.widgets) % 3
            self.gauges_grid.addWidget(led, row, col)
            self.widgets[key] = led
        
        # Clear inputs
        self.key_input.clear()
        self.unit_input.clear()
    
    def generate_image_from_data(self, data):
        """Generate AI image based on serial data"""
        # Smart prompt generation based on data content
        data_lower = data.lower()
        
        # LED state detection
        if 'led' in data_lower:
            if any(word in data_lower for word in ['on', '1', 'true', 'high']):
                prompt = "bright glowing LED light bulb, illuminated, green glow, turned on"
            elif any(word in data_lower for word in ['off', '0', 'false', 'low']):
                prompt = "dark LED light bulb, turned off, dim, not illuminated"
            else:
                prompt = f"LED indicator, electronic component, {data}"
        
        # Temperature detection
        elif 'temp' in data_lower or 'temperature' in data_lower:
            # Extract number if possible
            import re
            numbers = re.findall(r'\d+\.?\d*', data)
            if numbers:
                temp = float(numbers[0])
                if temp > 30:
                    prompt = "hot temperature, red thermometer, heat indicator, warm"
                elif temp < 10:
                    prompt = "cold temperature, blue thermometer, ice, freezing"
                else:
                    prompt = "comfortable temperature, green thermometer, moderate"
            else:
                prompt = "digital thermometer showing temperature reading"
        
        # Humidity detection
        elif 'humidity' in data_lower or 'humid' in data_lower:
            prompt = "water droplets, humidity sensor, moisture level indicator"
        
        # Light/brightness detection
        elif 'light' in data_lower or 'bright' in data_lower:
            prompt = "light sensor, brightness indicator, illumination level"
        
        # Distance detection
        elif 'distance' in data_lower or 'range' in data_lower:
            prompt = "ultrasonic distance sensor, radar, measurement"
        
        # Motion detection
        elif 'motion' in data_lower or 'movement' in data_lower:
            prompt = "motion sensor, PIR detector, movement indicator"
        
        # Status messages
        elif 'success' in data_lower or 'ok' in data_lower or 'ready' in data_lower:
            prompt = "green checkmark, success indicator, positive status"
        elif 'error' in data_lower or 'fail' in data_lower:
            prompt = "red X mark, error indicator, warning sign, alert"
        
        # Default - use the data itself
        else:
            prompt = f"electronic sensor display showing: {data}, digital interface, technology"
        
        # Generate the image
        self.image_widget.update_image(prompt)
    
    def generate_custom_image(self):
        """Generate image from custom prompt"""
        prompt = self.custom_prompt_input.text().strip()
        if prompt:
            self.image_widget.update_image(prompt)
            self.custom_prompt_input.clear()
        else:
            QMessageBox.warning(self, "Error", "Please enter a custom prompt")
    
    def on_error(self, error):
        self.raw_text.append(f"<span style='color: #FF6B6B;'>⚠️ {error}</span>")
        QMessageBox.warning(self, "Serial Error", error)
    
    def on_status_changed(self, status):
        self.status_label.setText(f"Status: {status}")
        if status == "Connected":
            self.status_label.setStyleSheet("color: #4CAF50;")
        else:
            self.status_label.setStyleSheet("color: #FF6B6B;")
    
    def send_data(self):
        """Send data to Arduino"""
        data = self.send_input.text().strip()
        if not data:
            return
        
        if self.serial_thread and self.serial_thread.isRunning():
            if self.serial_thread.send_data(data):
                self.raw_text.append(f"<span style='color: #4EC9B0;'>➤ Sent: {data}</span>")
                self.send_input.clear()
            else:
                QMessageBox.warning(self, "Error", "Failed to send data")
        else:
            QMessageBox.warning(self, "Error", "Not connected to serial port")
    
    def save_log(self):
        """Save logged data to file"""
        if not self.data_log:
            QMessageBox.information(self, "Info", "No data to save")
            return
        
        filename, _ = QFileDialog.getSaveFileName(
            self, "Save Log", 
            f"serial_log_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            "CSV Files (*.csv);;JSON Files (*.json);;Text Files (*.txt)"
        )
        
        if not filename:
            return
        
        try:
            if filename.endswith('.csv'):
                # Save as CSV
                with open(filename, 'w', newline='', encoding='utf-8') as f:
                    # Get all unique keys from parsed data
                    all_keys = set()
                    for entry in self.data_log:
                        all_keys.update(entry['parsed'].keys())
                    
                    all_keys = sorted(all_keys)
                    
                    writer = csv.writer(f)
                    writer.writerow(['timestamp', 'raw'] + all_keys)
                    
                    for entry in self.data_log:
                        row = [entry['timestamp'], entry['raw']]
                        for key in all_keys:
                            row.append(entry['parsed'].get(key, ''))
                        writer.writerow(row)
            
            elif filename.endswith('.json'):
                # Save as JSON
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(self.data_log, f, indent=2)
            
            else:
                # Save as plain text
                with open(filename, 'w', encoding='utf-8') as f:
                    for entry in self.data_log:
                        f.write(f"[{entry['timestamp']}] {entry['raw']}\n")
            
            QMessageBox.information(self, "Success", f"Log saved to {filename}")
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save log:\n{str(e)}")
    
    def closeEvent(self, event):
        """Clean up when closing"""
        self.disconnect_serial()
        event.accept()


# Integration function for PyDuino IDE
def open_graphical_serial_monitor(parent=None):
    """Open the graphical serial monitor"""
    dialog = GraphicalSerialMonitor(parent)
    dialog.show()
    return dialog


if __name__ == "__main__":
    from PyQt5.QtWidgets import QApplication
    import sys
    
    app = QApplication(sys.argv)
    monitor = GraphicalSerialMonitor()
    monitor.show()
    sys.exit(app.exec_())