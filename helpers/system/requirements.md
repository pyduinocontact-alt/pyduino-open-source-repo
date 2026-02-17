# System.py - Requirements & Dependencies Guide

## 📦 Quick Installation

### Minimal Setup (Basic Functionality)
```bash
pip install psutil
```

### Recommended Setup (Full Features)
```bash
pip install psutil py-cpuinfo
```

### Windows Full Setup (Maximum Compatibility)
```bash
pip install psutil py-cpuinfo wmi
```

### Install All at Once
```bash
pip install -r requirements.txt
```

---

## 📋 Dependency Breakdown

### 1. **psutil** (Highly Recommended)
**Version:** 5.9.0 or higher  
**License:** BSD  
**Purpose:** Cross-platform system and process utilities

**What it enables:**
- ✅ Accurate RAM detection (total, used, free)
- ✅ CPU cores and threads count
- ✅ CPU frequency and load percentage
- ✅ Disk usage statistics
- ✅ Network interfaces
- ✅ Battery status and percentage
- ✅ System uptime and boot time
- ✅ Process count
- ✅ Temperature sensors (Linux)
- ✅ Fan information (if available)
- ✅ Swap memory information

**Without psutil:**
- RAM detection: ❌ Limited or "N/A"
- CPU info: ⚠️ Basic only
- Disk info: ❌ "N/A"
- Battery: ❌ "N/A"
- Network: ❌ "N/A"

**Installation:**
```bash
pip install psutil
```

---

### 2. **py-cpuinfo** (Recommended)
**Version:** 9.0.0 or higher  
**License:** MIT  
**Purpose:** Get detailed CPU information

**What it enables:**
- ✅ Accurate CPU brand name (e.g., "Intel Core i7-9750H")
- ✅ CPU features and flags
- ✅ Better CPU model detection

**Without py-cpuinfo:**
- CPU name: ⚠️ May show generic name like "AMD64 Family 23 Model 104"
- Falls back to PowerShell/wmic on Windows
- Falls back to /proc/cpuinfo on Linux

**Installation:**
```bash
pip install py-cpuinfo
```

---

### 3. **wmi** (Windows Only - Optional)
**Version:** 1.5.1 or higher  
**License:** MIT  
**Purpose:** Windows Management Instrumentation access

**Platform:** Windows only  
**What it enables:**
- ✅ Fast hardware detection (CPU, GPU, Motherboard)
- ✅ BIOS information
- ✅ System manufacturer and model
- ✅ Serial numbers
- ✅ Better GPU detection

**Without WMI:**
- Falls back to PowerShell (slower but works)
- Falls back to wmic command (deprecated)
- Still functional but may be slower

**Installation (Windows only):**
```bash
pip install wmi
```

**Note:** WMI requires `pywin32` which is automatically installed.

---

## 🎯 Feature Matrix by Dependencies

| Feature | No Deps | +psutil | +py-cpuinfo | +wmi (Win) |
|---------|---------|---------|-------------|------------|
| CPU Name | ⚠️ Basic | ⚠️ Basic | ✅ Full | ✅ Fast |
| CPU Cores | ✅ Yes | ✅ Accurate | ✅ Accurate | ✅ Accurate |
| CPU Load | ❌ No | ✅ Yes | ✅ Yes | ✅ Yes |
| RAM Total | ❌ No | ✅ Yes | ✅ Yes | ✅ Yes |
| RAM Used/Free | ❌ No | ✅ Yes | ✅ Yes | ✅ Yes |
| GPU Name | ⚠️ Basic | ⚠️ Basic | ⚠️ Basic | ✅ Best |
| Disk Usage | ❌ No | ✅ Yes | ✅ Yes | ✅ Yes |
| Battery | ❌ No | ✅ Yes | ✅ Yes | ✅ Yes |
| Network | ❌ No | ✅ Yes | ✅ Yes | ✅ Yes |
| Uptime | ❌ No | ✅ Yes | ✅ Yes | ✅ Yes |
| Temperature | ❌ No | ⚠️ Linux | ⚠️ Linux | ⚠️ Limited |
| Manufacturer | ⚠️ Basic | ⚠️ Basic | ⚠️ Basic | ✅ Yes |
| Model | ⚠️ Basic | ⚠️ Basic | ⚠️ Basic | ✅ Yes |
| Motherboard | ❌ No | ❌ No | ❌ No | ✅ Yes (Win) |
| BIOS | ❌ No | ❌ No | ❌ No | ✅ Yes (Win) |

Legend:
- ✅ Full support
- ⚠️ Limited/Basic
- ❌ Not available

---

## 🔧 Platform-Specific Requirements

### Windows
```bash
# Minimum
pip install psutil

# Recommended (for full features)
pip install psutil py-cpuinfo wmi
```

**System Tools Needed:** None (all built-in)

---

### Linux
```bash
# Python packages
pip install psutil py-cpuinfo

# System tools (optional, for advanced features)
sudo apt install lshw lspci lsusb pciutils usbutils  # Ubuntu/Debian
sudo dnf install lshw pciutils usbutils              # Fedora/RHEL
```

**For temperature monitoring:**
```bash
sudo apt install lm-sensors  # Ubuntu/Debian
sudo dnf install lm_sensors  # Fedora/RHEL
```

---

### macOS
```bash
# Python packages
pip install psutil py-cpuinfo
```

**System Tools:** All built-in (uses `sysctl`, `system_profiler`)

---

## 📊 Installation Scenarios

### Scenario 1: Lightweight Installer Bot
**Goal:** Minimal dependencies, basic system detection

```bash
pip install psutil
```

**You get:**
- CPU cores, threads, frequency
- RAM total and usage
- Disk space
- OS detection
- Architecture
- Battery status (if laptop)
- Basic network info

**Perfect for:** Quick system checks, installer scripts

---

### Scenario 2: Full System Information Tool
**Goal:** Complete hardware detection

```bash
pip install psutil py-cpuinfo wmi  # Windows
pip install psutil py-cpuinfo      # Linux/Mac
```

**You get:**
- Everything from Scenario 1, plus:
- Detailed CPU name and specs
- GPU detection (manufacturer/model)
- System manufacturer and model
- Motherboard info (Windows)
- BIOS version (Windows)
- Better hardware compatibility checks

**Perfect for:** System analysis, hardware monitoring, tech support tools

---

### Scenario 3: Cross-Platform Development
**Goal:** Works everywhere with minimal setup

```bash
pip install psutil
# py-cpuinfo optional but nice to have
```

**Strategy:**
- Use `psutil` for core functionality
- Gracefully handle missing dependencies
- Test on all target platforms

---

## 🧪 Testing Your Installation

### Quick Test
```python
import system

# Run the built-in test
system.test()
```

### Check What's Available
```python
import system

# Try to import optional dependencies
try:
    import psutil
    print("✅ psutil installed")
except ImportError:
    print("❌ psutil not installed")

try:
    import cpuinfo
    print("✅ py-cpuinfo installed")
except ImportError:
    print("❌ py-cpuinfo not installed")

try:
    import wmi
    print("✅ wmi installed (Windows)")
except ImportError:
    print("⚠️  wmi not installed (Windows only)")
```

### Test Specific Features
```python
import system

# Test RAM (requires psutil)
ram = system.system.identify("RAM")
print(f"RAM: {ram}")
if ram == "N/A":
    print("⚠️  Install psutil for RAM detection")

# Test CPU (better with py-cpuinfo)
cpu = system.system.identify("CPU")
print(f"CPU: {cpu}")

# Test GPU
gpu = system.system.identify("GPU")
print(f"GPU: {gpu}")

# Test Battery (requires psutil)
battery = system.system.identify("BATTERY")
print(f"Battery: {battery}")
```

---

## 🐛 Troubleshooting

### Issue: "psutil not installed" warning
**Solution:**
```bash
pip install psutil
```

---

### Issue: "wmi not installed" (Windows)
**Solution:**
```bash
pip install wmi
```

**Note:** If installation fails, you may need Visual C++ Build Tools:
- Download from: https://visualstudio.microsoft.com/visual-cpp-build-tools/
- Or use: `pip install wmi --no-cache-dir`

---

### Issue: CPU shows generic name on Windows
**Solution:**
```bash
pip install py-cpuinfo
```

Or it will use PowerShell fallback (automatic).

---

### Issue: Permission errors on Linux
**Solution:** Some features need root access:
```bash
sudo python3 system.py
```

Or install system tools:
```bash
sudo apt install lshw lm-sensors
```

---

### Issue: Import errors after installation
**Solution:** Ensure you're using the right Python environment:
```bash
# Check Python version
python --version

# Check where pip installs to
pip show psutil

# If using virtual environment
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

---

## 📦 requirements.txt

For easy installation, create a `requirements.txt` file:

```txt
# Minimal (basic functionality)
psutil>=5.9.0

# Recommended (full features)
py-cpuinfo>=9.0.0

# Windows only (advanced hardware detection)
wmi>=1.5.1; sys_platform == 'win32'
```

Then install:
```bash
pip install -r requirements.txt
```

---

## 🚀 Recommended Setup by Use Case

### For Installer Bots
```bash
pip install psutil py-cpuinfo
```
**Why:** Need accurate CPU/RAM/GPU detection for compatibility checks.

---

### For System Monitoring
```bash
pip install psutil
```
**Why:** Need real-time CPU, RAM, disk, network stats.

---

### For Hardware Inventory
```bash
pip install psutil py-cpuinfo wmi  # Windows
pip install psutil py-cpuinfo      # Linux/Mac
```
**Why:** Need complete hardware details for asset management.

---

### For Quick Scripts
```bash
pip install psutil
```
**Why:** Fast to install, covers most common use cases.

---

## ✅ Verification Checklist

After installation, verify everything works:

- [ ] `import system` works without errors
- [ ] `system.system.identify("CPU")` returns CPU name
- [ ] `system.system.identify("RAM")` returns RAM amount (not "N/A")
- [ ] `system.system.identify("GPU")` returns GPU name
- [ ] `system.system.identify("DISK")` returns disk usage (not "N/A")
- [ ] `system.system.get_summary()` displays full table
- [ ] `system.test()` runs without errors

---

## 📝 Summary

### Absolute Minimum (Works but limited):
```bash
# No pip installs required - uses only Python stdlib
python system.py
```

### Recommended Minimum (90% features):
```bash
pip install psutil
python system.py
```

### Full Featured (100% features):
```bash
pip install psutil py-cpuinfo wmi  # Windows
pip install psutil py-cpuinfo      # Linux/Mac
python system.py
```

---

**Choose based on your needs! All dependency levels are supported with graceful fallbacks.** 🎯