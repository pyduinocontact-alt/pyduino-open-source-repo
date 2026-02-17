# Enhanced System Module - Complete Guide

## 🚀 New Features

Your system module now has **3 powerful capabilities**:

1. ✅ **System Detection** - Detect ANY system component
2. ✅ **App Detection** - Check if ANY app is installed
3. ✅ **File Search** - Search files blazingly fast

---

## 📦 Quick Setup

```bash
# Place both files in your project
system.py
files.py

# Import
from helpers import system
from helpers import files
```

---

## 1️⃣ CHECK IF VS CODE EXISTS

```python
from helpers.system import system

# Method 1: Using identify
vscode = system.identify("VSCODE")
print(vscode)
# Output: "Installed (v1.85.1)" or "Not Installed"

# Method 2: Using aliases
vscode = system.identify("VISUAL_STUDIO_CODE")
vscode = system.identify("CODE")

# Method 3: Check if installed
vscode = system.identify("VSCODE")
if "Installed" in vscode:
    print("✅ VS Code is installed!")
    print(f"Details: {vscode}")
else:
    print("❌ VS Code not found")
```

---

## 2️⃣ CHECK ANY APP

```python
from helpers.system import system

# Check any app by name
chrome = system.check_app("Chrome")
firefox = system.check_app("Firefox")
git = system.check_app("Git")
node = system.check_app("Node")
python = system.check_app("Python")
docker = system.check_app("Docker")
slack = system.check_app("Slack")
discord = system.check_app("Discord")
spotify = system.check_app("Spotify")
steam = system.check_app("Steam")

print(chrome)
# Output: "Installed: C:\Program Files\Google\Chrome\Application\chrome.exe"
# or "Not Found: Chrome"

# Example: Check multiple apps
apps_to_check = ["Chrome", "VS Code", "Git", "Docker", "Node"]
for app in apps_to_check:
    status = system.check_app(app)
    if "Installed" in status:
        print(f"✅ {app}: {status}")
    else:
        print(f"❌ {app}: Not installed")
```

---

## 3️⃣ GET ALL INSTALLED APPS

```python
from helpers.system import system

# Get list of major installed apps
apps = system.identify("INSTALLED_APPS")
print(apps)
# Output: "15 apps: Chrome, Firefox, VS Code, Git, Node, Docker, ..."

# Alternative aliases
apps = system.identify("APPS")
apps = system.identify("APPLICATIONS")
```

---

## 4️⃣ FILE SEARCH - BLAZINGLY FAST

### Basic Search

```python
from helpers import files

# Search for files by pattern
results = files.search("*.py")  # Find all Python files
results = files.search("*.txt", path="C:\\Users\\YourName\\Documents")
results = files.search("test*")  # Files starting with 'test'

for file in results:
    print(file)
```

### Find by Name

```python
from helpers import files

# Find files containing 'config' in name
results = files.find("config")

# Find exact filename
results = files.find("config.json", exact=True)

# Limit results
results = files.find("test", max_results=10)

for file in results:
    print(file)
```

### Find by Extension

```python
from helpers import files

# Find all PDFs
pdfs = files.find_by_extension("pdf")

# Find all images
images = files.find_by_extension(".jpg")
images = files.find_by_extension("png")

# Find all code files
python_files = files.find_by_extension("py")
js_files = files.find_by_extension("js")

for file in pdfs:
    print(file)
```

### Find Recent Files

```python
from helpers import files

# Files modified in last 24 hours
recent = files.find_recent(hours=24)

# Files modified in last week
recent = files.find_recent(hours=168)

for file in recent:
    print(f"{file['name']} - Modified: {file['modified']}")
    print(f"  Size: {file['size']} bytes")
    print(f"  Path: {file['path']}")
```

### Find Large Files

```python
from helpers import files

# Find files larger than 100MB
large = files.find_large(min_size_mb=100)

# Find files larger than 1GB
huge = files.find_large(min_size_mb=1000)

for file in large:
    print(f"{file['name']} - {file['size_mb']:.2f} MB")
    print(f"  Path: {file['path']}")
```

### Quick Search in Common Locations

```python
from helpers import files

# Search in Desktop, Documents, Downloads, etc.
results = files.quick_search("report")

# Search for specific file types
documents = files.quick_search("project", file_type="document")
images = files.quick_search("photo", file_type="image")
videos = files.quick_search("video", file_type="video")
code = files.quick_search("main", file_type="code")

for file in results:
    print(file)
```

### Get File Info

```python
from helpers import files

# Get detailed info about a file
info = files.info("C:\\path\\to\\file.txt")

print(f"Name: {info['name']}")
print(f"Size: {info['size_mb']:.2f} MB")
print(f"Created: {info['created']}")
print(f"Modified: {info['modified']}")
print(f"Extension: {info['extension']}")
print(f"Directory: {info['directory']}")
```

---

## 🎯 COMPLETE EXAMPLES

### Example 1: Installer Dependency Checker

```python
from helpers.system import system

def check_dependencies():
    """Check if all required tools are installed"""
    
    print("🔍 Checking dependencies...\n")
    
    required = {
        "VS Code": "code editor",
        "Git": "version control",
        "Node": "JavaScript runtime",
        "Python": "Python runtime",
    }
    
    optional = {
        "Docker": "containerization",
        "VS": "C++ compilation",
    }
    
    # Check required
    print("Required:")
    missing = []
    for app, description in required.items():
        status = system.check_app(app)
        if "Installed" in status:
            print(f"  ✅ {app} ({description})")
        else:
            print(f"  ❌ {app} ({description}) - NOT FOUND")
            missing.append(app)
    
    # Check optional
    print("\nOptional:")
    for app, description in optional.items():
        status = system.check_app(app)
        if "Installed" in status:
            print(f"  ✅ {app} ({description})")
        else:
            print(f"  ⚠️  {app} ({description}) - Not installed")
    
    # Summary
    if missing:
        print(f"\n❌ Missing {len(missing)} required tools: {', '.join(missing)}")
        return False
    else:
        print("\n✅ All required dependencies installed!")
        return True

check_dependencies()
```

### Example 2: Find Configuration Files

```python
from helpers import files

def find_configs():
    """Find all configuration files"""
    
    print("🔍 Searching for configuration files...\n")
    
    patterns = [
        "*.json",
        "*.yaml",
        "*.yml",
        "*.ini",
        "*.conf",
        "*.config",
    ]
    
    home = os.path.expanduser("~")
    
    for pattern in patterns:
        print(f"Looking for {pattern}...")
        results = files.search(pattern, path=home, max_results=10)
        
        for file in results[:5]:
            info = files.info(file)
            print(f"  📄 {info['name']}")
            print(f"     {file}")
    
find_configs()
```

### Example 3: Cleanup Large Files

```python
from helpers import files

def find_cleanup_candidates():
    """Find large files that might be cleanup candidates"""
    
    print("🔍 Finding large files...\n")
    
    large_files = files.find_large(min_size_mb=500, max_results=20)
    
    if not large_files:
        print("✅ No large files found (>500MB)")
        return
    
    total_size = sum(f['size_mb'] for f in large_files)
    
    print(f"Found {len(large_files)} large files ({total_size:.2f} MB total)\n")
    
    for i, file in enumerate(large_files, 1):
        print(f"{i}. {file['name']}")
        print(f"   Size: {file['size_mb']:.2f} MB")
        print(f"   Path: {file['path']}")
        print()

find_cleanup_candidates()
```

### Example 4: Dev Environment Check

```python
from helpers.system import system

def check_dev_environment():
    """Complete development environment check"""
    
    print("🛠️  Development Environment Check\n")
    
    # System info
    print("System:")
    print(f"  OS: {system.identify('OS')}")
    print(f"  CPU: {system.identify('CPU')}")
    print(f"  RAM: {system.identify('RAM')}")
    print(f"  Disk: {system.identify('DISK')}")
    
    # Editors
    print("\nCode Editors:")
    vscode = system.identify("VSCODE")
    print(f"  VS Code: {vscode}")
    
    # Development tools
    print("\nDevelopment Tools:")
    tools = ["Git", "Node", "Python", "Docker"]
    for tool in tools:
        status = system.check_app(tool)
        if "Installed" in status:
            print(f"  ✅ {tool}")
        else:
            print(f"  ❌ {tool}")
    
    # Compilers
    print("\nCompilers:")
    vs = system.identify("VISUAL_STUDIO")
    compiler = system.identify("COMPILER")
    print(f"  Visual Studio: {vs}")
    print(f"  C/C++: {compiler}")
    
    # GPU for ML
    print("\nMachine Learning:")
    gpu = system.identify("GPU")
    cuda = system.identify("CUDA")
    print(f"  GPU: {gpu}")
    print(f"  CUDA: {cuda}")

check_dev_environment()
```

### Example 5: Smart File Finder

```python
from helpers import files

def smart_find(query):
    """Intelligently find files based on query"""
    
    print(f"🔍 Searching for: {query}\n")
    
    # Try different search methods
    
    # 1. Quick search in common locations
    print("Quick search in common folders...")
    results = files.quick_search(query)
    if results:
        print(f"  Found {len(results)} files")
        for r in results[:5]:
            print(f"    {r}")
    
    # 2. Search by extension if query looks like an extension
    if query.startswith('.') or len(query) <= 4:
        print(f"\nSearching for {query} files...")
        results = files.find_by_extension(query)
        if results:
            print(f"  Found {len(results)} files")
            for r in results[:5]:
                print(f"    {r}")
    
    # 3. Search everywhere
    print(f"\nFull search for '{query}'...")
    results = files.find(query, max_results=10)
    if results:
        print(f"  Found {len(results)} files")
        for r in results:
            print(f"    {r}")
    else:
        print("  No files found")

smart_find("config")
smart_find(".py")
smart_find("README")
```

---

## 📚 FULL API REFERENCE

### System Detection

```python
# System info
system.identify("CPU")
system.identify("RAM")
system.identify("GPU")
system.identify("OS")
system.identify("DISK")

# Apps
system.identify("VSCODE")
system.identify("VISUAL_STUDIO")
system.identify("INSTALLED_APPS")

# Check specific app
system.check_app("Chrome")
system.check_app("Git")
system.check_app("Docker")
```

### File Search

```python
# Search patterns
files.search("*.py", path="/home/user", max_results=100)

# Find by name
files.find("config", exact=False)

# Find by extension
files.find_by_extension("txt")

# Find recent
files.find_recent(hours=24)

# Find large
files.find_large(min_size_mb=100)

# Quick search
files.quick_search("document", file_type="document")

# Get file info
files.info("/path/to/file.txt")
```

---

## ⚡ PRO TIPS

### 1. Cache App Checks

```python
# Don't check repeatedly
vscode = system.identify("VSCODE")  # First call
# Use vscode variable from now on

# Bad (slow):
if "Installed" in system.identify("VSCODE"):
    if "Installed" in system.identify("VSCODE"):
        ...

# Good (fast):
vscode = system.identify("VSCODE")
if "Installed" in vscode:
    if "Installed" in vscode:
        ...
```

### 2. Limit Search Results

```python
# Don't search everything
results = files.find("test", max_results=10)  # Stops after 10

# Bad:
results = files.search("*")  # Searches EVERYTHING

# Good:
results = files.search("*.py", max_results=50)  # Limited
```

### 3. Use Quick Search for Speed

```python
# Quick search only looks in common folders
results = files.quick_search("report")  # FAST

# Full search looks everywhere
results = files.find("report")  # SLOWER but thorough
```

---

## 🎉 SUMMARY

You can now:

✅ **Check VS Code:** `system.identify("VSCODE")`  
✅ **Check ANY app:** `system.check_app("AppName")`  
✅ **List all apps:** `system.identify("INSTALLED_APPS")`  
✅ **Search files:** `files.search("*.txt")`  
✅ **Find by name:** `files.find("config")`  
✅ **Find by extension:** `files.find_by_extension("py")`  
✅ **Find recent files:** `files.find_recent(hours=24)`  
✅ **Find large files:** `files.find_large(min_size_mb=100)`  
✅ **Quick search:** `files.quick_search("document")`  
✅ **Get file info:** `files.info("path/to/file")`  

**Ask ANYTHING about your system - it will answer!** 🚀