"""
Script to add comprehensive logging to PYDUINOide.py
Run this script to create a new version with extensive logging
"""

import os
import datetime

# Read the original file
with open('PYDUINOide.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Create backup
backup_name = f'PYDUINOide_backup_{datetime.datetime.now().strftime("%Y%m%d_%H%M%S")}.py'
with open(backup_name, 'w', encoding='utf-8') as f:
    f.write(content)
print(f"✅ Backup created: {backup_name}")

# Add logging imports at the top after the warnings filter
logging_setup = '''
# ============================================
# COMPREHENSIVE LOGGING SETUP
# ============================================
import logging
from datetime import datetime as dt

# Create logs directory if it doesn't exist
os.makedirs('logs', exist_ok=True)

# Setup logging with both file and console output
log_filename = f'logs/pyduino_{dt.now().strftime("%Y%m%d_%H%M%S")}.log'

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s [%(levelname)s] %(name)s:%(funcName)s:%(lineno)d - %(message)s',
    handlers=[
        logging.FileHandler(log_filename, encoding='utf-8'),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger('PyDuino')
logger.info('='*80)
logger.info('PYDUINO IDE STARTING')
logger.info(f'Log file: {log_filename}')
logger.info('='*80)
'''

# Insert after warnings.filterwarnings
content = content.replace(
    "import warnings\nwarnings.filterwarnings('ignore', category=DeprecationWarning)\n",
    f"import warnings\nwarnings.filterwarnings('ignore', category=DeprecationWarning)\n{logging_setup}\n"
)

# Add logging to key functions
replacements = [
    # Version info
    ('version = "3.0.0"', 'version = "3.0.0"\nlogger.info(f\'PyDuino IDE Version: {version}\')'),
    
    # github() function
    ('def github(save_path="funcs.pifunc", show_progress=True):',
     'def github(save_path="funcs.pifunc", show_progress=True):\n    logger.info(f\'Starting github() - save_path={save_path}, show_progress={show_progress}\')'),
    
    # CompileWorker init
    ('class CompileWorker(QThread):\n    status = pyqtSignal(str)',
     'class CompileWorker(QThread):\n    status = pyqtSignal(str)'),
    
    ('    def __init__(self, file_path, libraries=None, externals=None):\n        super().__init__()\n        self.file_path = file_path',
     '    def __init__(self, file_path, libraries=None, externals=None):\n        super().__init__()\n        logger.info(f\'CompileWorker init - file_path={file_path}\')\n        logger.debug(f\'Libraries: {libraries}\')\n        logger.debug(f\'Externals: {externals}\')\n        self.file_path = file_path'),
    
    # CompileWorker run
    ('    def run(self):\n        try:\n            self.status.emit("🟢 CompileWorker started")',
     '    def run(self):\n        logger.info(\'CompileWorker.run() started\')\n        try:\n            self.status.emit("🟢 CompileWorker started")\n            logger.debug(\'Status emitted: CompileWorker started\')'),
    
    # IjraaGUI init
    ('class IjraaGUI(QMainWindow):\n    def __init__(self):\n        super().__init__()\n        self.current_file = None',
     'class IjraaGUI(QMainWindow):\n    def __init__(self):\n        super().__init__()\n        logger.info(\'IjraaGUI.__init__() called\')\n        self.current_file = None'),
    
    # setup_ui
    ('    def setup_ui(self):\n        self.setWindowTitle(f"PyDuino {version} - AI-Powered Arduino Editor")',
     '    def setup_ui(self):\n        logger.info(\'Setting up UI\')\n        self.setWindowTitle(f"PyDuino {version} - AI-Powered Arduino Editor")\n        logger.debug(f\'Window title set: PyDuino {version}\')'),
    
    # compile_and_upload
    ('    def compile_and_upload(self):\n        def error(self,error):',
     '    def compile_and_upload(self):\n        logger.info(\'compile_and_upload() called\')\n        logger.debug(f\'Current file: {self.current_pyd_file}\')\n        logger.debug(f\'INO folder: {self.current_ino_folder}\')\n        def error(self,error):\n            logger.error(f\'Compile error: {error}\')'),
    
    # main function
    ('def main():\n    app = QApplication(sys.argv)',
     'def main():\n    logger.info(\'=\'*80)\n    logger.info(\'MAIN FUNCTION STARTED\')\n    logger.info(\'=\'*80)\n    logger.info(\'Creating QApplication\')\n    app = QApplication(sys.argv)\n    logger.info(\'QApplication created successfully\')'),
    
    # on_download_complete
    ('    def on_download_complete():\n        nonlocal splash, download_dialog\n        print("✅ Download complete! Closing download dialog...")',
     '    def on_download_complete():\n        nonlocal splash, download_dialog\n        logger.info(\'on_download_complete() called\')\n        print("✅ Download complete! Closing download dialog...")'),
    
    # show_splash_screen
    ('    def show_splash_screen():\n        nonlocal splash\n        print("✅ show_splash_screen() called")',
     '    def show_splash_screen():\n        nonlocal splash\n        logger.info(\'show_splash_screen() called\')\n        print("✅ show_splash_screen() called")'),
    
    # show_main_window
    ('    def show_main_window():\n        nonlocal main_window, splash\n        splash.update_status("Ready!")',
     '    def show_main_window():\n        nonlocal main_window, splash\n        logger.info(\'show_main_window() called\')\n        splash.update_status("Ready!")'),
    
    # File existence check
    ('    if os.path.exists("assets/funcs.pifunc") and os.path.exists("libs"):\n        print("✅ Files already exist, skipping download")',
     '    logger.info(\'Checking if required files exist\')\n    funcs_exists = os.path.exists("assets/funcs.pifunc")\n    libs_exists = os.path.exists("libs")\n    logger.debug(f\'funcs.pifunc exists: {funcs_exists}\')\n    logger.debug(f\'libs folder exists: {libs_exists}\')\n    if funcs_exists and libs_exists:\n        logger.info(\'Files already exist, skipping download\')\n        print("✅ Files already exist, skipping download")'),
    
    # Entry point
    ('if __name__ == "__main__":\n    main()',
     'if __name__ == "__main__":\n    try:\n        logger.info(\'=\'*80)\n        logger.info(\'PYDUINO IDE ENTRY POINT\')\n        logger.info(\'=\'*80)\n        main()\n    except Exception as e:\n        logger.critical(f\'Fatal error in main: {type(e).__name__}: {e}\', exc_info=True)\n        raise\n    finally:\n        logger.info(\'=\'*80)\n        logger.info(\'PYDUINO IDE SHUTTING DOWN\')\n        logger.info(\'=\'*80)'),
]

# Apply all replacements
for old, new in replacements:
    if old in content:
        content = content.replace(old, new)
        print(f"✅ Applied replacement: {old[:50]}...")
    else:
        print(f"⚠️  Could not find: {old[:50]}...")

# Add more detailed logging in critical sections
additional_logging = [
    # In github() function - after try
    ('        with httpx.Client(timeout=60.0) as client:',
     '        logger.debug(f\'Creating HTTP client with 60s timeout\')\n        with httpx.Client(timeout=60.0) as client:'),
    
    # After HTTP requests
    ('            funcs_resp.raise_for_status()',
     '            funcs_resp.raise_for_status()\n            logger.info(f\'funcs.pifunc downloaded successfully ({len(funcs_resp.content)} bytes)\')'),
    
    ('            zip_resp.raise_for_status()',
     '            zip_resp.raise_for_status()\n            logger.info(f\'Arduino libraries downloaded successfully ({len(zip_resp.content)} bytes)\')'),
    
    # File operations
    ('        with open(save_path, "wb") as f:\n            f.write(funcs_resp.content)',
     '        logger.debug(f\'Writing funcs.pifunc to {save_path}\')\n        with open(save_path, "wb") as f:\n            f.write(funcs_resp.content)\n        logger.info(f\'funcs.pifunc saved to {save_path}\')'),
    
    # Exception handling
    ('    except Exception as e:\n        if progress_dialog:\n            progress_dialog.close()\n        err_msg = f"❌ GitHub setup failed: {e}"',
     '    except Exception as e:\n        logger.error(f\'GitHub setup failed: {type(e).__name__}: {e}\', exc_info=True)\n        if progress_dialog:\n            progress_dialog.close()\n        err_msg = f"❌ GitHub setup failed: {e}"'),
]

for old, new in additional_logging:
    if old in content:
        content = content.replace(old, new)
        print(f"✅ Added detailed logging: {old[:40]}...")

# Write the new version
output_file = 'PYDUINOide_with_logging.py'
with open(output_file, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"\n{'='*60}")
print(f"✅ Success! New file created: {output_file}")
print(f"📋 Backup saved as: {backup_name}")
print(f"{'='*60}")
print("\nNow you can:")
print(f"1. Replace PYDUINOide.py with {output_file}")
print(f"   mv {output_file} PYDUINOide.py")
print("2. Run the application - logs will be in the 'logs' folder")
print("3. Each run creates a new log file with timestamp")
