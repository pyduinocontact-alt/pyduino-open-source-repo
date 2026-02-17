╔════════════════════════════════════════════════════════════════════════════╗
║                                                                            ║
║                    🎉 WELCOME TO PYDUINO IDE 3.4.0! 🎉                     ║
║                                                                            ║
║              AI-Powered Arduino Development Environment                    ║
║                                                                            ║
╚════════════════════════════════════════════════════════════════════════════╝

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

                         ✅ INSTALLATION SUCCESSFUL!

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


📦 VERSION: 3.4.0
🏢 PUBLISHER: PyDuino IDE Team
🌐 WEBSITE: pyduino-official.blogspot.com
📧 SUPPORT: pyduino.contact@gmail.com


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

                    ⚠️  CRITICAL: ANTIVIRUS WARNING ⚠️

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


   🛡️ WINDOWS DEFENDER / ANTIVIRUS MAY FLAG PYDUINO AS MALWARE!

   WHY THIS HAPPENS:
   ═══════════════════════════════════════════════════════════════════════

   PyDuino IDE extracts TWO legitimate executable files during installation:

   1. 📟 arduino-cli.exe  - Official Arduino command-line tool
   2. 🐍 python-3.14.2.exe - Official Python installer

   These are SAFE, LEGITIMATE tools required for PyDuino to function.

   However, antivirus software often flags:
   • Self-extracting installers as suspicious
   • Unsigned executable files as potential threats
   • Files that modify system settings (Python installer)


   ⚠️  FALSE POSITIVE - THIS IS NOT MALWARE!
   ═══════════════════════════════════════════════════════════════════════

   Both files are official, unmodified releases from:
   • Arduino CLI: https://github.com/arduino/arduino-cli
   • Python: https://www.python.org/downloads/


   🔧 WHAT YOU MUST DO TO PREVENT DELETION:
   ═══════════════════════════════════════════════════════════════════════

   OPTION 1: Add PyDuino Folder to Exclusions (RECOMMENDED)
   ─────────────────────────────────────────────────────────────────────
   
   Windows Defender:
   1. Open Windows Security (Start > Settings > Privacy & Security > Windows Security)
   2. Click "Virus & threat protection"
   3. Scroll down to "Virus & threat protection settings"
   4. Click "Manage settings"
   5. Scroll to "Exclusions" and click "Add or remove exclusions"
   6. Click "Add an exclusion" > "Folder"
   7. Navigate to PyDuino installation folder (usually C:\Program Files\PyDuino IDE)
   8. Click "Select Folder"

   Other Antivirus (Avast, AVG, Norton, McAfee, etc.):
   1. Open your antivirus software
   2. Find "Exclusions" or "Exceptions" or "Whitelist" settings
   3. Add the PyDuino installation folder
   4. Add these specific files:
      • arduino-cli.exe
      • python-3.14.2.exe
      • PYDUINOide.exe (main application)


   OPTION 2: Temporarily Disable Real-Time Scanning During First Launch
   ─────────────────────────────────────────────────────────────────────
   
   ⚠️  ONLY if you trust the source of this installer:
   1. Temporarily disable real-time protection
   2. Launch PyDuino IDE for the first time
   3. Complete the setup (Tools > Setup Arduino CLI)
   4. Re-enable real-time protection
   5. Add PyDuino folder to exclusions (see Option 1)


   🚨 IF YOUR ANTIVIRUS ALREADY DELETED FILES:
   ═══════════════════════════════════════════════════════════════════════

   1. Open your antivirus quarantine/vault
   2. Restore these files:
      • arduino-cli.exe
      • python-3.14.2.exe
   3. Add PyDuino folder to exclusions (see Option 1 above)
   4. Run the installer again if files cannot be restored


   ✅ VERIFY THESE FILES ARE LEGITIMATE:
   ═══════════════════════════════════════════════════════════════════════

   arduino-cli.exe SHA256:
   Official source: https://github.com/arduino/arduino-cli/releases
   
   python-3.14.2.exe SHA256:
   Official source: https://www.python.org/downloads/release/python-3142/

   You can verify file hashes using PowerShell:
   Get-FileHash -Path "C:\Path\To\File.exe" -Algorithm SHA256


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

                        🚀 GETTING STARTED IN 3 STEPS

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


STEP 1: 🛠️ FIRST-TIME SETUP (REQUIRED)
───────────────────────────────────────────────────────────────────────────

   Launch PyDuino IDE and go to:
   
   ➜  Tools > Setup Arduino CLI And Install Dependencies
   
   This will:
   ✓ Download Arduino libraries from GitHub
   ✓ Install Arduino CLI configuration
   ✓ Set up Python 3.14.2 (if needed)
   ✓ Create notification system
   ✓ Download AI-powered block definitions
   
   ⚠️  This is a ONE-TIME SETUP. Takes 2-5 minutes with internet connection.
   ⚠️  Internet connection required for initial setup.
   ⚠️  If antivirus blocks this, see ANTIVIRUS WARNING section above!


STEP 2: 🔌 CONNECT YOUR ARDUINO
───────────────────────────────────────────────────────────────────────────

   1. Plug your Arduino board into a USB port
   2. PyDuino will auto-detect it
   3. If not detected, check:
      • USB cable is data-capable (not charge-only)
      • Arduino drivers are installed
      • Try different USB port


STEP 3: ✨ START CODING!
───────────────────────────────────────────────────────────────────────────

   • Press Ctrl+B to toggle the AI Blocks Panel
   • Drag blocks into your code editor
   • Use AI Assistants for help (Ctrl+Shift+A/H/P)
   • Compile & Upload with Ctrl+U


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

                        🌟 KEY FEATURES AT YOUR FINGERTIPS

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


🧩 HYBRID PROGRAMMING
   • Visual drag-and-drop blocks for rapid prototyping
   • Full Arduino C++ text editor for complete control
   • Real-time variable detection and display (20+ types)
   • Smart code completion with special utility blocks
   • Hover info panel with type + description
   • Vivid VS Code-style syntax highlighting


🤖 FOUR AI ASSISTANT SYSTEM
   • Arduino AI (Ctrl+Shift+A) - Expert in Arduino C++ code
   • Header AI (Ctrl+Shift+H) - Specialized in .h file creation
   • Python AI (Ctrl+Shift+P) - Python-Arduino serial communication
   • ERROR Fixer - Automatic debugging on compilation errors
   • All with strict system prompts for accurate responses


⚡ INTELLIGENT COMPILATION
   • One-click compile and upload (Ctrl+U)
   • Automatic library detection and installation
   • Python MODE for dynamic code generation (!python)
   • Real-time console output with progress
   • Comprehensive error reporting with AI debugging
   • Build profiles (FQBN + flags) and board selection


📡 BUILT-IN SERIAL MONITOR
   • Standalone window (Ctrl+Shift+S)
   • Real-time data with timestamps
   • Configurable baud rates (9600-460800)
   • Export logs and copy output
   • Safe crash-resistant operation


🎨 MODERN DARK THEME UI
   • Optimized for extended coding sessions
   • Gradient accents with purple/blue scheme
   • Drag-and-drop visual feedback
   • Collapsible block categories
   • Loading splash screen with progress animation
   • Built-in console for compilation output


🌐 CLOUD-POWERED FEATURES
   • Dynamic block download from GitHub
   • Auto-download latest function definitions
   • Progress dialogs for all downloads
   • Graceful fallback to local cache
   • Automatic Arduino library extraction

📂 PROJECT WORKSPACE
   • Open folder workspace with project tree
   • Quick file picker and workspace search
   • File operations: open, rename, delete, duplicate, move


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

                           ⌨️ ESSENTIAL SHORTCUTS

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


   Ctrl+B              Toggle AI Blocks Panel
   Ctrl+U              Compile & Upload to Arduino
   Ctrl+Shift+S        Open Serial Monitor
   Ctrl+Shift+G        Open GUI Serial Monitor
   
   Ctrl+Shift+A        Arduino AI Assistant
   Ctrl+Shift+H        Header AI Assistant
   Ctrl+Shift+P        Python AI Assistant
   Ctrl+Shift+L        Setup Arduino CLI (First Time)
   Ctrl+P              Quick File Picker
   Ctrl+Shift+F        Workspace Search
   Ctrl+Alt+F          Format Document
   Ctrl+R              Outline / Symbols
   
   Ctrl+N              New File
   Ctrl+O              Open File
   Ctrl+S              Save File
   Ctrl+Z / Ctrl+Y     Undo / Redo


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

                          💡 PRO TIPS FOR SUCCESS

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


   ✨ Use "Send with Code" in AI chat for context-aware help
   
   🔍 Hover over blocks to see AI-generated descriptions
   
   🐛 When compilation fails, click "Call AI for help!" for instant debugging
   
   📊 Variables panel updates automatically every second
   
   🔄 Run blocks can auto-install Python packages with ! syntax
   
   🐍 Use Python MODE (!python) for dynamic Arduino code generation
   
   🔔 Desktop notifications (via winotify) alert when AI finishes
   
   💾 Save your work frequently - PyDuino auto-creates .ino files
   
   📡 Serial Monitor runs in separate window - perfect for dual monitors
   
   🎯 All AI responses stay clickable - use past suggestions anytime
   
   🔒 Privacy controls - opt out of AI training in each assistant


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

                          🆕 WHAT'S NEW IN 3.3.0

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


   🧭 Outline / Symbols panel for quick navigation
   
   ⚡ Autocomplete + snippets with improved insert behavior
   
   🧠 Hover info panel with type + description (stable, scrollable)
   
   🧩 Board Manager & Library Manager (search/install/update)
   
   📈 Serial Plotter for live numeric graphs
   
   🧰 Build Profiles (FQBN + flags)
   
   📂 Open Folder workspaces with project tree
   
   🔎 Quick file picker + workspace search
   
   🧩 Snippets library + Settings UI
   
   🧯 Inline errors/warnings + file badges
   
   🎨 Vivid VS Code-style syntax highlighting (expanded palette)


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

                          📚 NEED HELP? WE'VE GOT YOU!

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


   📖 Full Documentation: Help > About PyDuino IDE (inside the app)
   
   🌐 Website: pyduino-official.blogspot.com
   
   📧 Email Support: pyduino.contact@gmail.com
   
   🐛 Bug Reports: Use the email above with "[BUG]" in subject
   
   💡 Feature Requests: Email us with "[FEATURE]" in subject
   
   ❓ Troubleshooting: Check the detailed guide in Help menu


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

                          ⚠️ IMPORTANT NOTES

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


   🛡️ ANTIVIRUS PROTECTION:
      • PyDuino extracts arduino-cli.exe and python-3.14.2.exe
      • These are LEGITIMATE official tools, NOT malware
      • Add PyDuino folder to antivirus exclusions (see top of this document)
      • Windows Defender may quarantine files - restore them from quarantine
      • This is a FALSE POSITIVE - both files are safe and verified
   
   🌐 INTERNET CONNECTION REQUIRED FOR:
      • First-time setup (Tools > Setup Arduino CLI)
      • AI Assistant features
      • Downloading latest blocks
      • Auto-installing libraries
   
   💾 AFTER SETUP, YOU CAN WORK OFFLINE FOR:
      • Writing and editing code
      • Compiling sketches
      • Uploading to Arduino
      • Using Serial Monitor
      • Accessing local blocks
   
   🔒 PRIVACY:
      • Opt out of AI training in each assistant
      • No telemetry or usage analytics
      • Conversations stored locally only in history.pydch
      • Your code stays on your machine
      • Secure cloud-based API (built-in)


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

                          🎓 QUICK START EXAMPLE

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


   TRY THIS: Classic Arduino Blink Program

   1. Launch PyDuino IDE
   2. Type or drag these blocks:

      void setup() {
        pinMode(13, OUTPUT);
      }

      void loop() {
        digitalWrite(13, HIGH);
        delay(1000);
        digitalWrite(13, LOW);
        delay(1000);
      }

   3. Press Ctrl+U to compile and upload
   4. Watch your Arduino's LED blink!

   🤖 OR ASK THE AI:
      • Open Arduino AI Assistant (Ctrl+Shift+A)
      • Type: "Create a blink program for pin 13"
      • Click "🔄 Replace Whole Code"
      • Press Ctrl+U to upload!


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

                    🔧 TROUBLESHOOTING COMMON ISSUES

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


   ❌ "PyDuino won't start" or "Files missing"
      → Your antivirus deleted arduino-cli.exe or python-3.14.2.exe
      → Restore from quarantine and add PyDuino folder to exclusions
      → See ANTIVIRUS WARNING section at the top
   
   ❌ "Arduino not detected"
      → Check USB cable (must support data, not just charging)
      → Install Arduino drivers from arduino.cc
      → Try different USB port
      → Use Serial Monitor's "↺ Refresh Ports" button
   
   ❌ "Compilation failed"
      → Run Tools > Setup Arduino CLI first
      → Check internet connection for library downloads
      → Click "🤖 Call AI for help!" in error window
      → Check console output for detailed error messages
   
   ❌ "Python not found"
      → PyDuino auto-installs Python 3.14.2 on first run
      → If blocked, restore python-3.14.2.exe from antivirus quarantine
      → Manually run python-3.14.2.exe from PyDuino folder
   
   ❌ "AI not responding"
      → Check internet connection (AI requires online access)
      → Wait up to 60 seconds for timeout
      → Try rephrasing your question
      → Check if conversation history is too long (max 8000 chars)
   
   ❌ "Download fails on startup"
      → Check internet connection
      → Retry by deleting assets/funcs.pifunc and libs/ folder
      → Fallback to local cache activates automatically
   
   ❌ "Serial Monitor shows garbled text"
      → Wrong baud rate - must match Arduino code Serial.begin(...)
      → Try common values: 9600, 115200
      → Check USB cable quality


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

                          🌟 COMMUNITY & FEEDBACK

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


   We're constantly improving PyDuino IDE based on YOUR feedback!

   ⭐ Share your projects with us at pyduino.contact@gmail.com
   💬 Tell us what features you want
   🐛 Report bugs to help us improve
   📝 Write reviews and tutorials
   🎨 Share your workflow tips

   Your input helps make PyDuino better for everyone!


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


╔════════════════════════════════════════════════════════════════════════════╗
║                                                                            ║
║              🎉 THANK YOU FOR CHOOSING PYDUINO IDE 3.3.0! 🎉               ║
║                                                                            ║
║         We hope you have an amazing and productive time creating           ║
║              incredible Arduino projects with AI assistance!               ║
║                                                                            ║
║                    Happy Coding! 🚀✨🤖                                     ║
║                                                                            ║
╚════════════════════════════════════════════════════════════════════════════╝


                          © 2026 PyDuino IDE Team
                          Built with ❤️ and AI
                          

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

                    👉 READY TO START? LAUNCH PYDUINO IDE NOW! 👈
              (Remember to add PyDuino to antivirus exclusions first!)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


PYDUINO IDE 3.4.0
=================

Installation completed.

Version: 3.4.0
Publisher: PyDuino IDE Team
Support: pyduino.contact@gmail.com
Website: pyduino-official.blogspot.com

Critical startup note
---------------------
Some antivirus tools may quarantine:
- `arduino-cli.exe`
- `python-3.14.2.exe`

These are required dependencies. If quarantined, restore them and add the PyDuino folder to exclusions.

What changed in 3.4.0
---------------------
1) Local AI is now the active backend path
- AI runs through local `llama-server` (`http://localhost:<port>`).
- `AI Settings` now focuses on offline/local model setup.
- Online mode is shown but disabled in the UI.

2) AI tool-command system inside assistant chat
- Added tool commands: `/web`, `/scrape`, `/rag`, `/rag.webrag`, `/default`, `/calc`, `/time`, `/find`, `/read`, `/helpcmd`.
- Explicit approval dialog for AI-requested tool execution.
- Sender vs unsender behavior is implemented in chat flow.

3) Mention-based context attachment for AI
- Type `@filename` in assistant input to attach workspace file content automatically.
- Multiple files can be attached per prompt with safety limits.

4) Expanded local AI model controls
- Auto-detect `llama.cpp` path.
- Model scanning from `models/` plus optional `8GB/16GB` recommendation folders.
- Manual GGUF override path, optional mmproj path.
- Runtime controls: threads, context size, n_predict, n_gpu_layers.

5) Startup dependency decision flow
- On launch, app checks required resources (`libs`, `library.json`, `assets/funcs.pifunc`).
- User can choose:
  - download dependencies,
  - skip download (when already present),
  - create dummy placeholders for missing dependencies.

6) Workspace and tooling improvements
- Open folder shortcut (`Ctrl+K`) with project tree actions.
- Search workspace (`Ctrl+Shift+F`) and quick file picker (`Ctrl+P`).
- Build profiles persisted in `sketch.json`.
- Board and Library managers with search/install/update actions.
- Serial monitor, serial plotter, and GUI serial monitor entry.

7) Editor and settings updates
- Autosave timer and unsaved-file close prompt.
- Editor settings: auto-close, auto-indent, tabs/spaces, tab size, hover mode.
- Snippets library stored in `assets/snippets.json`.

Quick start
-----------
1. Run one-time setup:
   `Tools > Setup Arduino CLI And Install Dependencies of Pyduino IDE`
2. Configure AI:
   `Tools > AI Settings` and select a local `.gguf` model.
3. Connect board and upload:
   `Ctrl+U`

Top shortcuts
-------------
- `Ctrl+B`: Toggle blocks panel
- `Ctrl+U`: Compile and upload
- `Ctrl+Shift+S`: Serial monitor
- `Ctrl+Shift+G`: GUI serial monitor
- `Ctrl+Shift+A`: Arduino AI assistant
- `Ctrl+Shift+H`: Header AI assistant
- `Ctrl+Shift+P`: Python AI assistant
- `Ctrl+Shift+L`: Setup Arduino CLI
- `Ctrl+K`: Open folder workspace
- `Ctrl+Alt+F`: Format document
- `Ctrl+R`: Outline / symbols

Thank you for using PyDuino IDE 3.4.0.
