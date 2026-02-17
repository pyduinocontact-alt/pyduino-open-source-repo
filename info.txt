# PyDuino IDE 3.4.0

## AI-Powered Arduino Development Environment

PyDuino IDE is a modern, intelligent integrated development environment that revolutionizes Arduino programming by combining traditional text-based coding with visual block programming and cutting-edge AI assistance.

---

## 🎯 Core Philosophy

PyDuino bridges the gap between visual programming and professional development, offering:
- **Visual blocks** for rapid prototyping and learning
- **Full-featured text editor** for complete control
- **AI assistants** for intelligent code generation and debugging
- **Seamless compilation** directly to Arduino hardware

---

## ✨ Key Features

### 🧩 Hybrid Block + Text Programming
- **Drag-and-drop blocks** from an intelligent sidebar (`Ctrl+B`)
- Blocks automatically insert code snippets at cursor position
- **Dynamic variable detection** - automatically extracts and displays declared variables
- Full Arduino C++ syntax support
- Special utility blocks: Backspace, Delete, Space, Tab, Enter, NewLN
- **Real-time variable parsing** - detects:
  - Primitive types: `int`, `float`, `double`, `long`, `byte`, `bool`, `boolean`, `char`
  - Unsigned variants: `unsigned int`, `unsigned long`, `unsigned char`, `short`, `unsigned short`
  - String type: `String`
  - Const modifiers: `const int`, `const float`, etc.
  - Library objects: `Servo`, `LiquidCrystal`, etc.
  - Array declarations: `int[]`, `float[]`, etc.

### 🤖 Triple AI Assistant System

Three specialized AI assistants powered by strict system prompts, each optimized for specific tasks:

#### 1. **Arduino AI Assistant** (`Ctrl+Shift+A`)
- Expert in Arduino C++ code
- Understands `setup()` and `loop()` structures
- Generates complete sketches or targeted fixes
- Provides surgical code patches using Python `code.replace()` syntax
- Can execute Python verification code with permission
- **Python Features Allowed**:
  - `run` blocks with `! library1 library2` for auto-install
  - One run block maximum per response
  - Omit `!` if no libraries needed
- **Strict Output Rules**:
  - Major changes: Output in proper markdown `cpp` blocks
  - Small fixes: Output Python patch with `code = code.replace("old", "new")`
  - ONE continuous code block per response
  - Never break code into multiple blocks

#### 2. **Header File (.h) AI Assistant** (`Ctrl+Shift+H`)
- Specialized in Arduino header file creation
- Automatically includes proper header guards
- Maintains clean separation between `.h` and `.cpp`
- Perfect for library development
- **Output Format**:
  - Full header: `h` markdown blocks
  - Edits: Python patch format
  - Always uses header guards
  - Never outputs `.cpp` files

#### 3. **Python Serial AI Assistant** (`Ctrl+Shift+P`)
- Expert in Python-Arduino serial communication
- Helps with `pyserial` implementations
- Generates scripts for data logging and control
- Bridges Arduino and Python ecosystems
- **Output Format**:
  - Full scripts: `python` markdown blocks
  - Small fixes: Python patch format
  - Run code only if needed with `run` blocks

#### 4. **ERROR Fixer Assistant** (Automatic)
- Activates automatically on compilation errors
- Analyzes Arduino CLI error output
- Provides direct suggestions like a best friend
- Gives fixed code and explains causes
- **Output Format**:
  - Major fixes: `cpp` blocks
  - Small edits: Python patch format

### 🔧 Intelligent Error Handling & AI Debug Assistant

When compilation fails, PyDuino provides:
- **Full Arduino CLI output** in styled dialog (800x500 window)
- **Success/Error detection** - different styling for each
- **AI-powered error analysis** with one-click assistance
- **Smart code suggestions** - AI generates fixes you can apply instantly
- **Code replacement options**: 
  - 🔄 Replace entire code
  - ✨ Apply surgical patches
  - 🐍 Execute verification code
- **Unique timestamp-based IDs** for all action buttons to prevent conflicts
- Copy error logs for debugging
- Desktop notifications via `winotify` when AI responds
- Scrollable text output with monospace font
- **Persistent button functionality** - all past AI responses remain interactive

### ⚡ Advanced Compilation System

- **One-click compile and upload** (`Ctrl+U`)
- **Automatic library detection** from `#include` statements using `extract_libraries_from_code()`
- **Library resolution** through `LIBRARY_HEADER_MAP`:
  - Maps header names to library names (e.g., `Adafruit_NeoPixel.h` → `Adafruit NeoPixel`)
- Support for both Arduino standard and external libraries
- **Core library filtering** - automatically skips:
  - `EEPROM`, `SPI`, `Wire`, `Servo`, `SoftwareSerial` (built-in libraries)
- **Background compilation worker** (`CompileWorker` QThread) with progress feedback
- **Python MODE support** - prefix files with `!python`:
  - Generates Arduino code dynamically using Python
  - Executes Python code and uses `result` variable
  - Automatically detects libraries from generated code
  - Writes final `.ino` file
- Real-time console output with status updates
- Automatic Arduino board detection via `find_arduino_port()`
- Memory usage statistics displayed after successful upload
- **External library support** - copies libraries from `libraries\` folder:
  - Wire, Adafruit_Circuit_Playground, Bridge, Esplora, Ethernet, Firmata, GSM
  - Keyboard, LiquidCrystal, Mouse, Robot_Control, Robot_Motor, RobotIRremote
  - SD, Servo, SpacebrewYun, Stepper, Temboo, TFT, WiFi

### 🧰 Board & Library Management

- **Board Manager** with core search/install/update
- **Library Manager** with search/install/upgrade
- **Build Profiles** for board FQBN + flags
- **Missing library auto-install prompt**

### ✨ Editor Experience

- **Autocomplete + snippets** (Ctrl+Space)
- **Outline / Symbols** panel (Ctrl+R)
- **Hover info panel** with type + description
- **Inline errors/warnings** with file badges
- **Vivid VS Code-style syntax highlighting**
- **Format document** (Ctrl+Alt+F)

### 📂 Workspace & Project Tools

- **Open Folder** workspace with project tree
- **Quick file picker** (Ctrl+P)
- **Workspace search** (Ctrl+Shift+F)
- **File operations**: open, rename, delete, duplicate, move

### 📡 Built-in Serial Monitor (`Ctrl+Shift+S`)

**Safe, crash-resistant PyQt5 Serial Monitor** that ONLY displays data:
- **Standalone window** for clean workflow (900x600)
- **SerialReader QThread** for background non-blocking reading
- Real-time data visualization with timestamps (`[YYYY-MM-DD HH:MM:SS]`)
- **Configurable baud rates**: 9600, 19200, 38400, 57600, 115200, 230400, 460800
- Automatic port detection via `serial.tools.list_ports`
- **↺ Refresh Ports** button for dynamic device detection
- Export logs to text files with timestamp preservation
- Copy output to clipboard with confirmation feedback
- **Robust error handling** - all serial operations wrapped in try/except
- UTF-8 decoding with error replacement
- **Safe disconnect** - 500ms wait for thread cleanup
- Auto-scrolling to newest data (unless user is reading earlier text)
- Dark theme with console-style colors (`#0F0F23` background, `#00ff88` text)
- **Does NOT execute any user-provided code** - read-only display
- **Serial Plotter** for live numeric graphs
- **GUI Serial Monitor** for graphical view

### 💬 Interactive AI Chat System

Each AI assistant features a sophisticated chat interface:
- **Send with Code**: Includes your current sketch for context-aware help
- **Send Normal**: Ask general questions
- **Conversation history** stored in `history.pydch` (JSON format)
  - `logs(write=True, role="user/assistant", text="...")` for persistence
  - Full history sent to AI: `system_prompt + chat_history`
- **Executable responses with unique timestamp IDs**: 
  - Full code blocks with "🔄 Replace Whole Code" button
  - Python patches with "✨ Apply Code Patch" button
  - Runnable Python code with "🐍 Run Python Code" button
- **Safe Python execution in run blocks**:
  - Captures stdout to `io.StringIO()`
  - Supports `! library1 library2` for auto pip install via `pip_install()`
  - Sends execution results back to AI for continuation
  - Error handling shows execution errors in chat
- **Privacy controls**: "🔒 Opt out of AI training" checkbox
- **Clear chat history** for fresh starts with confirmation dialog
- **Multiple extraction methods** for malformed AI responses:
  - Standard markdown: `r'```(?:cpp|arduino|h|python)\s*\n(.*?)```'`
  - Aggressive: Extract between first and last backticks
  - Ultra-aggressive: Remove ALL backticks and clean
- **Action link handling** via `anchorClicked.connect(on_action_link_clicked)`
- **Gradient button styling** with hover effects and shadows
- **900x700 dialog window** with purple/blue gradient header

### 🎨 Modern, Intuitive UI

- **Dark theme** optimized for extended coding sessions
  - Background: `qlineargradient(#0F0F23 → #1A1A2E)`
  - Code editor: `#1A1A2E` with `#E0E0E0` text
- **Gradient accents** with purple/blue color scheme:
  - Primary: `#667EEA → #764BA2`
  - Success: `#4CAF50`
  - Warning: `#FF9800`
  - Error: `#FF6B6B`
- **Drag-and-drop visual feedback**:
  - `DraggableItemButton` with grab cursor
  - `DropTextEdit` with animated drop position
  - Gradient line painting at drop position
- **Collapsible block categories** (`CollapsibleCategory` widget):
  - Dynamic gradient: `#FF6B6B → #FF8E53` (for variables)
  - Static gradient: `#667EEA → #764BA2` (for functions)
  - `▶/▼` toggle indicators
  - `QGraphicsDropShadowEffect` for depth
- **Built-in Console** (`Console` class):
  - Monospace font (Consolas 10pt)
  - `#0d1117` background with `#c9d1d9` text
  - `log()` method with auto-scrolling
  - `clear_console()` for reset
  - 250px maximum height
  - Integrated below code editor
- **Toolbar quick access** to frequently used features with 32x32 icons
- **Status bar** with gradient background and helpful shortcuts
- **Responsive layout** with `QSplitter` (340px sidebar, 900px editor)
- **Fusion style** with custom `QPalette`:
  - Window: `QColor(26, 26, 46)`
  - Text: `QColor(224, 224, 224)`
  - Highlight: `QColor(102, 126, 234)`
- **Logo icon** (`logo.png`/`logo.ico`) for window and notifications
- **Loading splash screen** on startup with animated progress bar

### 📂 Smart File Management

- **Native .pyd format** for PyDuino projects
- **Automatic .ino folder generation** with random 12-character suffixes (using `generate_random_name()`)
  - Format: `{basename}_{random12chars}/`
  - Contains matching `.ino` file for Arduino IDE compatibility
- **Open Arduino .ino files** directly
- **Dual-format auto-save** ensures compatibility:
  - Saves to `.pyd` file
  - Mirrors content to `.ino` file in associated folder
- **Random name generation**: `''.join(random.choices(string.ascii_lowercase + string.digits, k=12))`
- Standard operations: New (`Ctrl+N`), Open (`Ctrl+O`), Save (`Ctrl+S`), Save As (`Ctrl+Shift+S`)
- **Unsaved changes warning** on New File operation

### 🌐 Cloud-Based Blocks & Functions

- **Dynamic block download** from GitHub repository with progress dialog
- `github()` function fetches `funcs.pyfunc` from:
  - URL: `https://raw.githubusercontent.com/programmercoder945/libs-blocks/main/funcs.pyfunc`
  - Arduino libraries: `https://raw.githubusercontent.com/pyduinocontact-alt/libs-arduino/main/arduino.zip`
  - Uses `httpx` with 60s timeout
  - **Progress dialog** shows download status (10% → 100%)
  - **Fallback mechanism**: Uses local `assets/funcs.pifunc` if network fails
  - Shows error dialog with 3s auto-close timer
  - Extracts Arduino libraries to `libs/` folder
- **Block structure normalization** via `normalize_funcs_dict()`:
  - Converts both list and dict formats to uniform `(code, description)` tuples
- **Function categories** stored in collapsible sections
- **Initial download on first run** with `DownloadProgressDialog`

### 🔐 API Integration

- **Proxy API endpoint**: Secure cloud-based API (built-in)
- **Secret key authentication**: `Pyduino-Secret` header
- **AI Worker Thread** (`AIWorker` QThread):
  - Max prompt length: 8000 characters
  - Supports multiple AI types: `arduino`, `h`, `python`, `ERROR`
  - Privacy: Optional AI training opt-out flag
  - Timeout: 60 seconds via `httpx`
- **Response handling**:
  - Checks for `"choices"` (OpenAI format) or `"candidates"` (Google format)
  - Extracts message content automatically
  - Error signals for timeout/network issues

### 📦 Dependency Management

- **Automatic Python installation** if not detected:
  - Checks via `python_exists()` function
  - Installs Python 3.14.2 with:
    - `/quiet` mode
    - `InstallAllUsers=1`
    - `PrependPath=1`
    - `Include_pip=1`
- **Pip package auto-installer** (`pip_install()` function):
  - Accepts list of packages: `["requests", "numpy", "pyserial"]`
  - Uses `sys.executable -m pip install`
  - Captures stdout/stderr
  - Raises `RuntimeError` on failure
- **One-time Arduino CLI setup** (`set_up_arduino_cli()`):
  - Downloads libraries from: `https://github.com/programmercoder945/libraries/archive/refs/heads/main.zip`
  - Extracts to `libraries/` folder
  - Creates `libs/notify.py` for desktop notifications
  - Creates `libs/runner.py` with error guard algorithm
  - Creates `arduino_clis.py` for core setup
  - Updates Arduino core index: `arduino-cli core update-index`
  - Installs AVR core: `arduino-cli core install arduino:avr`

---

## 🆕 What's New in Version 3.4.0

### Editor & Productivity
- **Autocomplete + snippets** with improved insert behavior
- **Outline / Symbols** panel for quick navigation
- **Hover info panel** with type + description (stable, scrollable)
- **Inline errors/warnings** with file badges in project tree
- **Vivid VS Code-style syntax highlighting** (expanded palette)
- **Formatting** for Arduino/C++ and Python modes

### Arduino Workflow
- **Board Manager** and **Library Manager** (search/install/update)
- **Build Profiles** with FQBN + flags
- **Serial Plotter** for live numeric graphs
- **Automatic missing library install prompt**

### Project & Files
- **Open Folder** workspace mode with project tree
- **Right-click file ops** (open, rename, delete, duplicate, move)
- **Quick file picker** and **workspace search**
- **Snippets library** and **Settings UI**
- **Session restore** for last workspace and file

---

## 🚀 Getting Started

### First-Time Setup

1. **Initial Launch**
   - PyDuino automatically downloads required files on first run
   - Progress dialog shows download status
   - Files are cached in `assets/` folder for future use

2. **Install Dependencies** (one-time setup via `Tools > Setup Arduino CLI`)
   - Downloads required Arduino libraries from GitHub
   - Sets up Arduino CLI configuration
   - Creates necessary project directories (`libs/`, `libraries/`, `assets/`)
   - Python 3.14.2 installs automatically if needed
   - Sets up notification system via `winotify`
   - Creates `funcs.pifunc` in `assets/` folder

3. **Connect Your Arduino**
   - Plug in your Arduino board via USB
   - PyDuino will auto-detect the port using `find_arduino_port()`
   - Looks for "Arduino" or "CH340" in device description

4. **Start Coding**
   - Toggle blocks panel with `Ctrl+B`
   - Drag blocks or type Arduino C++ code
   - Use AI assistants for help (`Ctrl+Shift+A/H/P`)
   - Compile and upload with `Ctrl+U`
   - Monitor output in built-in Console

### AI Power Commands

Maximize AI capabilities with these commands:
- **"use your code runner feature to do: (task)"** - AI generates and runs Python verification code
- **"use your replacing feature to fix/add (change)"** - AI provides surgical code patches using `code.replace()`
- **"send with code"** - Always includes current editor content for context
- **"execute this python code"** - AI can generate run blocks with auto-library install

### Python MODE Usage

Create dynamic Arduino code generation:

```python
!python
# Python code that generates Arduino code
result = """
void setup() {
  Serial.begin(9600);
}

void loop() {
  Serial.println("Generated by Python!");
  delay(1000);
}
"""
```

The `result` variable MUST contain the final Arduino code string.

---

## 🔑 Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+N` | New file |
| `Ctrl+O` | Open file |
| `Ctrl+S` | Save file |
| `Ctrl+Shift+S` | Save as / Serial Monitor |
| `Ctrl+Shift+G` | GUI Serial Monitor |
| `Ctrl+Z` | Undo |
| `Ctrl+Y` | Redo |
| `Ctrl+B` | Toggle blocks panel |
| `Ctrl+U` | Compile & Upload |
| `Ctrl+Alt+F` | Format document |
| `Ctrl+P` | Quick file picker |
| `Ctrl+Shift+F` | Workspace search |
| `Ctrl+R` | Outline / Symbols |
| `Ctrl+Shift+A` | Arduino AI Assistant |
| `Ctrl+Shift+H` | .h Header AI Assistant |
| `Ctrl+Shift+P` | Python Serial AI Assistant |
| `Ctrl+Shift+L` | Setup Arduino CLI |
| `Ctrl+Q` | Exit |

---

## 🏗️ Technical Architecture

### Core Classes

- **`IjraaGUI`** (Main Window):
  - Inherits `QMainWindow`
  - Manages all UI components and file operations
  - Window size: 1400x800, minimum 1200x600

- **`DropTextEdit`** (Code Editor):
  - Custom `QTextEdit` with drag-and-drop support
  - Handles drop events for block insertion
  - Paints animated drop cursor during drag
  - Stores error line numbers for highlighting

- **`Sidebar`** (Block Panel):
  - Fixed width: 340px
  - Contains `CollapsibleCategory` widgets
  - Updates variables every 1 second via `QTimer`
  - Gradient header: `#667EEA → #764BA2`

- **`CollapsibleCategory`** (Expandable Block Group):
  - Toggle button with `▶/▼` indicators
  - Container widget for `DraggableItemButton` items
  - Shadow effects for depth
  - Dynamic vs static styling

- **`DraggableItemButton`** (Individual Block):
  - Implements `mousePressEvent` for drag initiation
  - Sets `QMimeData` with block text
  - Tooltip shows AI-generated description
  - Shadow effects and hover states

- **`AssistantWindow`** (AI Chat Dialog):
  - Size: 900x700
  - Three dictionaries: `full_codes`, `patches`, `run_blocks`
  - Timestamp-based unique IDs: `f"{int(time.time() * 1000)}_{idx}"`
  - `QTextBrowser` for clickable action links

- **`CompileWorker`** (Background Compilation):
  - `QThread` subclass
  - Emits: `status` (str), `finished` (bool, str)
  - Filters core libraries via `_filtered_libs()`
  - Handles both normal and Python MODE

- **`AIWorker`** (Background AI Requests):
  - `QThread` subclass
  - Emits: `finished` (str), `error` (str)
  - 60-second timeout via `httpx`
  - Logs all conversations to `history.pydch`

- **`SerialReader`** (Serial Port Thread):
  - `QThread` subclass
  - Emits: `line_received` (str), `error` (str), `status` (str)
  - Non-blocking read with 0.5s timeout
  - UTF-8 decoding with error replacement
  - Clean shutdown via `stop()` method

- **`SerialMonitorDialog`** (Serial Monitor Window):
  - Standalone `QDialog` with `Qt.Window` flags
  - Size: 900x600
  - Port combo box auto-populated
  - Progress bar for connection status
  - Log storage in `_log_lines` list

- **`Console`** (Output Log Widget):
  - `QPlainTextEdit` with read-only mode
  - Monospace font: Consolas 10pt
  - `log(text)` - appends with newline
  - `clear_console()` - full reset
  - Auto-scrolls to end on new logs

- **`LoadingSplashScreen`** (Startup Screen):
  - Frameless window with transparent background
  - Size: 400x500, centered on screen
  - Gradient background with rounded corners
  - Logo display with fallback text
  - Indeterminate progress bar
  - Status label for loading updates

- **`DownloadProgressDialog`** (Download Window):
  - Modal dialog, size: 500x300
  - Logo display (tries `logo.png` then `logo.ico`)
  - Progress bar with gradient styling
  - Status and percentage labels
  - Auto-closes 500ms after completion

- **`DownloadWorker`** (Download Thread):
  - `QThread` subclass
  - Emits: `progress` (int, str), `finished`, `error` (str)
  - Downloads `funcs.pyfunc` and `arduino.zip`
  - Extracts to `assets/` and `libs/` folders

- **`Error`** / **`Errors`** (Error Dialog):
  - Shows compilation errors in 1000x100 window
  - Copy button with 2-second disabled feedback
  - AI assistance button triggers new `AIWorker`
  - Styled with red text for errors

### File Structure

```
pyduino/
├── PYDUINOide.py          # Main application
├── info.txt               # This documentation
├── logo.png / logo.ico    # Application icons
├── arduino-cli.exe        # Arduino compilation tool
├── python-3.14.2.exe      # Python installer
├── funcs.pifunc           # Local block definitions (deprecated)
├── history.pydch          # AI conversation log (JSON)
├── libraries.zip          # Downloadable libraries
├── assets/
│   └── funcs.pifunc       # Cached block definitions (current)
├── libs/
│   ├── notify.py          # Desktop notifications
│   └── runner.py          # Compilation engine
├── libraries/             # Arduino library headers
│   ├── Wire.h
│   ├── Servo.h
│   └── (other .h files)
└── (project folders)/
    ├── project_xxxx.pyd   # PyDuino source
    └── project_xxxx_randomsuffix/
        └── project_xxxx_randomsuffix.ino
```

### Network Endpoints

- **Blocks Repository**: `https://raw.githubusercontent.com/programmercoder945/libs-blocks/main/funcs.pyfunc`
- **Arduino Libraries**: `https://raw.githubusercontent.com/pyduinocontact-alt/libs-arduino/main/arduino.zip`
- **Libraries Archive**: `https://github.com/programmercoder945/libraries/archive/refs/heads/main.zip`
- **AI Proxy API**: Secure cloud endpoint (integrated)
  - POST with `Pyduino-Secret` header
  - Body: `{"prompt": str, "ai": str, "system_prompt": str, "ai_train": bool}`

### Data Formats

#### funcs.pifunc (JSON)
```json
{
  "category_name": {
    "code_snippet": "description"
  },
  "another_category": [
    "list_item1",
    "list_item2"
  ]
}
```

#### history.pydch (JSON)
```json
[
  {"role": "user", "text": "user message"},
  {"role": "assistant", "text": "AI response"}
]
```

---

## 💡 Tips & Tricks

- **Hover over blocks** to see AI-generated descriptions
- **Use "Send with Code"** for context-aware AI responses
- **Check the status bar** for helpful reminders
- **Enable notifications** (via `winotify`) to know when AI finishes processing
- **Use the error AI** when compilation fails for instant debugging
- **Console output** shows real-time compilation progress - watch for "✅ Build & Upload Successful"
- **Drag blocks anywhere** - even to specific positions in existing code
- **Variables update automatically** every 1 second
- **Run blocks** can install packages automatically with `! package1 package2`
- **Python MODE** allows dynamic code generation - use when you need computed values
- **Serial Monitor** runs in separate window - reposition for dual-monitor workflows
- **Action buttons persist** - you can use any past AI response at any time
- **Clear chat** to reset conversation context when starting new topic
- **Opt out of AI training** if working on proprietary code
- **First launch downloads** happen automatically - just wait for progress dialog

---

## 🛠️ Troubleshooting

### Compilation Issues
- **"Arduino not detected"**: Check USB connection and drivers
- **Library errors**: Run `Tools > Setup Arduino CLI` once
- **Permission errors**: Run as administrator on Windows
- **Port selection**: Use Serial Monitor's "↺ Refresh Ports" button

### AI Issues
- **"Prompt too long"**: Your code + message exceeds 8000 chars - break into smaller requests
- **Network errors**: GitHub fallback activates automatically for blocks
- **AI not responding**: Check internet connection, 60s timeout applies
- **Malformed responses**: Multiple extraction algorithms handle broken markdown

### Python MODE Issues
- **`result` not defined**: Your Python code must set `result = "arduino code"`
- **Library install fails**: Check pip and internet connection
- **Execution errors**: Review Python syntax in run blocks

### Serial Monitor Issues
- **Port not found**: Click "↺ Refresh Ports" or reconnect Arduino
- **No data**: Check baud rate matches Arduino code (`Serial.begin(...)`)
- **Garbled text**: Wrong baud rate - try common values (9600, 115200)

### Download Issues
- **Download fails**: Check internet connection, retry by deleting `assets/funcs.pifunc` and `libs/` folder
- **Stuck at splash screen**: Close and restart PyDuino, files will be redownloaded
- **Slow download**: Large Arduino library archive takes time, be patient

---

## 📧 Support & Contact

- **Email**: pyduino.contact@gmail.com
- **Issues**: Report bugs or request features
- **Version**: 3.4.0
- **Built with**: PyQt5, Arduino CLI, AI Integration, httpx, pyserial, winotify

---

## 📜 License

© 2026 PyDuino Project. Built with PyQt5.

---

## 🔒 Privacy & Security

- **AI training opt-out**: Available via checkbox in each assistant
- **Conversation history**: Stored locally in `history.pydch`
- **No telemetry**: PyDuino doesn't send usage analytics
- **Secure API**: Authentication via header-based secret key
- **Local compilation**: Arduino CLI runs on your machine
- **No code upload**: Only compiled binaries sent to Arduino hardware

---

## 🌟 Credits

- **Arduino**: Open-source electronics platform
- **PyQt5**: Cross-platform GUI framework
- **Arduino CLI**: Command-line Arduino tooling
- **httpx**: Modern HTTP client for Python
- **pyserial**: Serial port communication library
- **winotify**: Windows desktop notifications
- **markdown**: Markdown to HTML conversion

---

**Enjoy coding smarter and faster with PyDuino IDE 3.4.0! 🚀**
