import sys
import pyautogui
import time
import subprocess
import threading
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QFrame, QTextEdit, QGraphicsDropShadowEffect
)
from PyQt5.QtCore import Qt, QTimer, QThread, pyqtSignal, QPropertyAnimation, QEasingCurve, QRect
from PyQt5.QtGui import QFont, QColor, QPainter, QPen, QBrush, QLinearGradient, QPalette, QTextCursor
from subprocess import list2cmdline

# ── Palette ────────────────────────────────────────────────────────────────────
BG        = "#0D0D0D"
PANEL     = "#111111"
BORDER    = "#2A2A2A"
ACCENT    = "#E8FF00"       # neon chartreuse — the "crunch"
ACCENT2   = "#FF4500"       # warning / error orange-red
SUCCESS   = "#00FF88"       # mint green
TEXT      = "#E0E0E0"
TEXT_DIM  = "#555555"
MONO      = "Courier New"


# ── Worker thread ──────────────────────────────────────────────────────────────
class CommandWorker(QThread):
    log       = pyqtSignal(str)
    finished  = pyqtSignal(bool, str)   # success, message

    def __init__(self, command: str):
        super().__init__()
        self.command = command
        self.last_stdout = ""
        self.last_stderr = ""
        self.last_returncode = 0

    def run(self):
        self.log.emit(f"▶  Initiating sequence for: {self.command}")
        time.sleep(0.4)

        self.log.emit("⌛  Sleeping 5 s — hands off keyboard & mouse …")
        for i in range(5, 0, -1):
            self.log.emit(f"    {i}…")
            time.sleep(1)

        try:
            self.log.emit("⚡  Opening Run dialog (Win + R) …")
            pyautogui.hotkey("win", "r")
            time.sleep(1)

            self.log.emit("⚡  Typing 'cmd' …")
            pyautogui.write("cmd")
            pyautogui.press("enter")
            time.sleep(3)

            self.log.emit(f"⚡  Executing: {self.command}")
            pyautogui.write(self.command)
            pyautogui.press("enter")
            time.sleep(2)

            # Verify by trying the same command via subprocess as a check
            result = subprocess.run(
                self.command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=15
            )
            self.last_stdout = result.stdout or ""
            self.last_stderr = result.stderr or ""
            self.last_returncode = result.returncode
            if result.returncode == 0:
                self.log.emit(f"✔  stdout: {self.last_stdout.strip() or '(no output)'}")
                self.finished.emit(True, "Command ran successfully!")
            else:
                err = self.last_stderr.strip() or f"Exit code {result.returncode}"
                self.log.emit(f"✘  stderr: {err}")
                self.finished.emit(False, err)

        except subprocess.TimeoutExpired:
            self.finished.emit(False, "Command timed out after 15 s.")
        except Exception as e:
            self.finished.emit(False, str(e))


# ── Scanline overlay widget ────────────────────────────────────────────────────
class ScanlineWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WA_TransparentForMouseEvents)
        self.setAttribute(Qt.WA_NoSystemBackground)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setOpacity(0.04)
        pen = QPen(QColor("#ffffff"))
        pen.setWidth(1)
        painter.setPen(pen)
        y = 0
        while y < self.height():
            painter.drawLine(0, y, self.width(), y)
            y += 3
        painter.end()


# ── Main window ────────────────────────────────────────────────────────────────
class RunCommandWindow(QWidget):
    def __init__(self, prefill: str = "", auto_run: bool = False, exit_on_finish: bool = False):
        super().__init__()
        self.worker = None
        self._exit_on_finish = exit_on_finish
        self._build_ui(prefill)
        self._apply_styles()
        if auto_run:
            QTimer.singleShot(100, self.run_command)

    # ── UI construction ────────────────────────────────────────────────────────
    def _build_ui(self, prefill: str):
        self.setWindowTitle("CMD RUNNER")
        self.setFixedSize(620, 520)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Window)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self._drag_pos = None

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ── Outer card ────────────────────────────────────────────────────────
        self.card = QFrame(self)
        self.card.setObjectName("card")
        root.addWidget(self.card)

        card_layout = QVBoxLayout(self.card)
        card_layout.setContentsMargins(0, 0, 0, 0)
        card_layout.setSpacing(0)

        # ── Title bar ─────────────────────────────────────────────────────────
        title_bar = QFrame()
        title_bar.setObjectName("titleBar")
        title_bar.setFixedHeight(42)
        tb_layout = QHBoxLayout(title_bar)
        tb_layout.setContentsMargins(16, 0, 12, 0)

        lbl_title = QLabel("⬛  CMD RUNNER")
        lbl_title.setObjectName("titleLabel")

        btn_close = QPushButton("✕")
        btn_close.setObjectName("btnClose")
        btn_close.setFixedSize(28, 28)
        btn_close.clicked.connect(self.close)

        tb_layout.addWidget(lbl_title)
        tb_layout.addStretch()
        tb_layout.addWidget(btn_close)
        card_layout.addWidget(title_bar)

        # ── Separator line ────────────────────────────────────────────────────
        sep = QFrame()
        sep.setFrameShape(QFrame.HLine)
        sep.setObjectName("sep")
        card_layout.addWidget(sep)

        # ── Body ──────────────────────────────────────────────────────────────
        body = QFrame()
        body.setObjectName("body")
        body_layout = QVBoxLayout(body)
        body_layout.setContentsMargins(24, 20, 24, 20)
        body_layout.setSpacing(14)

        # Command input row
        row = QHBoxLayout()
        row.setSpacing(10)

        lbl_cmd = QLabel("$")
        lbl_cmd.setObjectName("prompt")
        lbl_cmd.setFixedWidth(18)

        self.input = QLineEdit()
        self.input.setObjectName("cmdInput")
        self.input.setPlaceholderText("enter command…")
        self.input.setText(prefill)
        self.input.returnPressed.connect(self.run_command)

        row.addWidget(lbl_cmd)
        row.addWidget(self.input)
        body_layout.addLayout(row)

        # Run button
        self.btn_run = QPushButton("RUN COMMAND")
        self.btn_run.setObjectName("btnRun")
        self.btn_run.setFixedHeight(42)
        self.btn_run.clicked.connect(self.run_command)
        body_layout.addWidget(self.btn_run)

        # Log pane
        self.log_box = QTextEdit()
        self.log_box.setObjectName("logBox")
        self.log_box.setReadOnly(True)
        self.log_box.setPlaceholderText("// output will appear here …")
        body_layout.addWidget(self.log_box)

        # Status bar
        self.lbl_status = QLabel("READY")
        self.lbl_status.setObjectName("statusReady")
        self.lbl_status.setAlignment(Qt.AlignCenter)
        body_layout.addWidget(self.lbl_status)

        card_layout.addWidget(body)

        # Scanline overlay
        self.scanlines = ScanlineWidget(self.card)
        self.scanlines.setGeometry(0, 0, 620, 520)
        self.scanlines.raise_()

        # Drop shadow on card
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(40)
        shadow.setOffset(0, 8)
        shadow.setColor(QColor(0, 0, 0, 180))
        self.card.setGraphicsEffect(shadow)

        self.show()

    # ── Styles ────────────────────────────────────────────────────────────────
    def _apply_styles(self):
        self.setStyleSheet(f"""
        /* ── Card ── */
        QFrame#card {{
            background: {PANEL};
            border: 1px solid {BORDER};
            border-radius: 6px;
        }}

        /* ── Title bar ── */
        QFrame#titleBar {{
            background: {BG};
            border-top-left-radius: 6px;
            border-top-right-radius: 6px;
        }}
        QLabel#titleLabel {{
            color: {ACCENT};
            font-family: '{MONO}';
            font-size: 11px;
            font-weight: bold;
            letter-spacing: 4px;
        }}
        QPushButton#btnClose {{
            background: transparent;
            color: {TEXT_DIM};
            border: none;
            font-size: 13px;
            border-radius: 14px;
        }}
        QPushButton#btnClose:hover {{
            background: {ACCENT2};
            color: #ffffff;
        }}

        /* ── Separator ── */
        QFrame#sep {{
            color: {ACCENT};
            max-height: 1px;
            background: {ACCENT};
        }}

        /* ── Body ── */
        QFrame#body {{
            background: transparent;
        }}

        /* ── Prompt ── */
        QLabel#prompt {{
            color: {ACCENT};
            font-family: '{MONO}';
            font-size: 18px;
            font-weight: bold;
        }}

        /* ── Input ── */
        QLineEdit#cmdInput {{
            background: {BG};
            color: {ACCENT};
            border: 1px solid {BORDER};
            border-radius: 4px;
            font-family: '{MONO}';
            font-size: 13px;
            padding: 8px 12px;
            selection-background-color: {ACCENT};
            selection-color: {BG};
        }}
        QLineEdit#cmdInput:focus {{
            border: 1px solid {ACCENT};
        }}

        /* ── Run button ── */
        QPushButton#btnRun {{
            background: {ACCENT};
            color: {BG};
            border: none;
            border-radius: 4px;
            font-family: '{MONO}';
            font-size: 12px;
            font-weight: bold;
            letter-spacing: 3px;
        }}
        QPushButton#btnRun:hover {{
            background: #ffffff;
        }}
        QPushButton#btnRun:pressed {{
            background: {SUCCESS};
        }}
        QPushButton#btnRun:disabled {{
            background: {BORDER};
            color: {TEXT_DIM};
            letter-spacing: 2px;
        }}

        /* ── Log box ── */
        QTextEdit#logBox {{
            background: {BG};
            color: {TEXT};
            border: 1px solid {BORDER};
            border-radius: 4px;
            font-family: '{MONO}';
            font-size: 11px;
            padding: 8px;
        }}
        QScrollBar:vertical {{
            background: {BG};
            width: 6px;
        }}
        QScrollBar::handle:vertical {{
            background: {BORDER};
            border-radius: 3px;
        }}

        /* ── Status labels ── */
        QLabel#statusReady {{
            color: {TEXT_DIM};
            font-family: '{MONO}';
            font-size: 10px;
            letter-spacing: 3px;
        }}
        QLabel#statusRunning {{
            color: {ACCENT};
            font-family: '{MONO}';
            font-size: 10px;
            letter-spacing: 3px;
        }}
        QLabel#statusOK {{
            color: {SUCCESS};
            font-family: '{MONO}';
            font-size: 10px;
            letter-spacing: 3px;
        }}
        QLabel#statusERR {{
            color: {ACCENT2};
            font-family: '{MONO}';
            font-size: 10px;
            letter-spacing: 3px;
        }}
        """)

    # ── Drag to move (frameless) ───────────────────────────────────────────────
    def mousePressEvent(self, e):
        if e.button() == Qt.LeftButton:
            self._drag_pos = e.globalPos() - self.frameGeometry().topLeft()

    def mouseMoveEvent(self, e):
        if e.buttons() == Qt.LeftButton and self._drag_pos:
            self.move(e.globalPos() - self._drag_pos)

    def mouseReleaseEvent(self, e):
        self._drag_pos = None

    # ── Helpers ───────────────────────────────────────────────────────────────
    def _set_status(self, name: str, text: str):
        self.lbl_status.setObjectName(name)
        self.lbl_status.setText(text)
        self.lbl_status.setStyle(self.lbl_status.style())   # force re-polish

    def _append_log(self, msg: str):
        self.log_box.append(msg)
        self.log_box.moveCursor(QTextCursor.End)

    # ── Run logic ─────────────────────────────────────────────────────────────
    def run_command(self):
        command = self.input.text().strip()
        if not command:
            self._append_log("✘  No command entered.")
            return

        self.log_box.clear()
        self.btn_run.setEnabled(False)
        self.btn_run.setText("RUNNING …")
        self._set_status("statusRunning", "⬡  RUNNING")

        self.worker = CommandWorker(command)
        self.worker.log.connect(self._append_log)
        self.worker.finished.connect(self._on_finished)
        self.worker.start()

    def _on_finished(self, success: bool, message: str):
        self.btn_run.setEnabled(True)
        self.btn_run.setText("RUN COMMAND")

        if success:
            self._append_log(f"\n✔  {message}")
        else:
            self._append_log(f"\n✘  {message}")

        if self._exit_on_finish and self.worker:
            if self.worker.last_stdout:
                print(self.worker.last_stdout, end="")
            if self.worker.last_stderr:
                print(self.worker.last_stderr, end="", file=sys.stderr)
            QTimer.singleShot(200, QApplication.instance().quit)


def run_headless(command: str) -> int:
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    if result.stdout:
        print(result.stdout, end="")
    if result.stderr:
        print(result.stderr, end="", file=sys.stderr)
    return result.returncode


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--run":
        cmd = " ".join(sys.argv[2:]).strip()
        if not cmd:
            print("No command provided.", file=sys.stderr)
            sys.exit(1)
        sys.exit(run_headless(cmd))

    if len(sys.argv) > 1 and sys.argv[1] == "--run-gui":
        cmd = " ".join(sys.argv[2:]).strip()
        if not cmd:
            print("No command provided.", file=sys.stderr)
            sys.exit(1)
        prefill = cmd
        auto_run = True
        exit_on_finish = True
    else:
        prefill = " ".join(sys.argv[1:]).strip() if len(sys.argv) > 1 else ""
        auto_run = False
        exit_on_finish = False
    app = QApplication(sys.argv)
    win = RunCommandWindow(prefill=prefill, auto_run=auto_run, exit_on_finish=exit_on_finish)
    win.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
