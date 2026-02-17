"""
system.py - Comprehensive System Detection Library
A lightweight, cross-platform system information module for installer bots and system analysis.
"""

import platform
import os
import subprocess
import sys
from typing import Optional, Union, Dict, List
import json
import re

try:
    import psutil
    HAS_PSUTIL = True
except ImportError:
    HAS_PSUTIL = False
    print("Warning: psutil not installed. Some features will be limited.")
    print("Install with: pip install psutil")

try:
    import cpuinfo
    HAS_CPUINFO = True
except ImportError:
    HAS_CPUINFO = False

# Windows-specific imports
if platform.system() == "Windows":
    try:
        import wmi
        HAS_WMI = True
    except ImportError:
        HAS_WMI = False


# Import file search module
try:
    from . import files
    HAS_FILES = True
except ImportError:
    try:
        import files
        HAS_FILES = True
    except ImportError:
        HAS_FILES = False
        print("Note: files.py not found. File search features disabled.")


class SystemInfo:
    """Main system information class"""
    
    def __init__(self):
        self._cache = {}
        self._os_type = platform.system()
        self._is_windows = self._os_type == "Windows"
        self._is_linux = self._os_type == "Linux"
        self._is_mac = self._os_type == "Darwin"
        
    def identify(self, component_name: str) -> str:
        """
        Identify and return information about a system component.
        NOW WITH INTELLIGENT AUTO-DETECTION - Ask anything!
        
        Args:
            component_name: Component to identify (CPU, RAM, OS, GPU, ARCH, etc.)
            
        Returns:
            String describing the component
        """
        component = component_name.upper().strip()
        
        # Use cache if available
        if component in self._cache:
            return self._cache[component]
        
        handlers = {
            "CPU": self._get_cpu,
            "RAM": self._get_ram,
            "OS": self._get_os,
            "GPU": self._get_gpu,
            "ARCH": self._get_arch,
            "DISK": self._get_disk,
            "STORAGE": self._get_disk,
            "NETWORK": self._get_network,
            "HOSTNAME": self._get_hostname,
            "USERNAME": self._get_username,
            "PYTHON": self._get_python_version,
            "MOTHERBOARD": self._get_motherboard,
            "BIOS": self._get_bios,
            "BATTERY": self._get_battery,
            "SCREEN": self._get_screen,
            "DISPLAY": self._get_screen,
            "RESOLUTION": self._get_resolution,
            "UPTIME": self._get_uptime,
            "BOOT_TIME": self._get_boot_time,
            "TIMEZONE": self._get_timezone,
            "LOCALE": self._get_locale,
            "CORES": self._get_cores,
            "THREADS": self._get_threads,
            "FREQUENCY": self._get_frequency,
            "TEMPERATURE": self._get_temperature,
            "TEMP": self._get_temperature,
            "FANS": self._get_fans,
            "PROCESSES": self._get_process_count,
            "LOAD": self._get_cpu_load,
            "MEMORY_USED": self._get_memory_used,
            "MEMORY_FREE": self._get_memory_free,
            "SWAP": self._get_swap,
            "PLATFORM": self._get_platform_detailed,
            "KERNEL": self._get_kernel,
            "DISTRIBUTION": self._get_distribution,
            "DISTRO": self._get_distribution,
            "VIRTUALIZATION": self._get_virtualization,
            "VM": self._get_virtualization,
            "CONTAINER": self._get_container,
            "DOCKER": self._get_docker,
            "MANUFACTURER": self._get_manufacturer,
            "MODEL": self._get_model,
            "SERIAL": self._get_serial,
            "UUID": self._get_uuid,
            "MAC": self._get_mac_address,
            "IP": self._get_ip_address,
            "PUBLIC_IP": self._get_public_ip,
            "WIFI": self._get_wifi_status,
            "BLUETOOTH": self._get_bluetooth,
            "USB": self._get_usb_devices,
            "PCI": self._get_pci_devices,
            "AUDIO": self._get_audio,
            "WEBCAM": self._get_webcam,
            "CAMERA": self._get_webcam,
            "PRINTER": self._get_printers,
            "VULKAN": self._get_vulkan,
            "VULKAN_SDK": self._detect_app,
            "OPENGL": self._get_opengl,
            "DIRECTX": self._get_directx,
            "CUDA": self._get_cuda,
            "OPENCL": self._get_opencl,
            "VISUAL_STUDIO": self._get_visual_studio,
            "VS": self._get_visual_studio,
            "VSCODE": self._get_vscode,
            "VISUAL_STUDIO_CODE": self._get_vscode,
            "CODE": self._get_vscode,
            "OPENBLAS": self._get_openblas,
            "COMPILER": self._get_compiler,
            "SHELL": self._get_shell,
            "TERMINAL": self._get_terminal,
            "DESKTOP": self._get_desktop_environment,
            "WINDOW_MANAGER": self._get_window_manager,
            "THEME": self._get_theme,
            "APPS": self._get_installed_apps,
            "INSTALLED_APPS": self._get_installed_apps,
            "APPLICATIONS": self._get_installed_apps,
        }
        
        handler = handlers.get(component)
        if handler:
            result = str(handler())
            self._cache[component] = result
            return result
        else:
            # INTELLIGENT AUTO-DETECTION
            # If not in handlers, try to detect it as an app or SDK
            result = self._detect_app(component_name)
            if result != f"Unknown: {component_name}":
                self._cache[component] = result
                return result
            
            return f"Unknown component: {component_name}"
    
    def is_type(self, value: str, type_name: str) -> bool:
        """
        Check if a value matches a certain category/type.
        
        Args:
            value: Value to check (usually from identify())
            type_name: Type to check against
            
        Returns:
            True if value matches the type
        """
        type_name = type_name.upper().strip()
        value_upper = str(value).upper()
        
        type_checks = {
            "NVIDIA": lambda v: "NVIDIA" in v or "GEFORCE" in v or "RTX" in v or "GTX" in v,
            "AMD": lambda v: "AMD" in v or "RADEON" in v or "RYZEN" in v,
            "INTEL": lambda v: "INTEL" in v or "CORE I" in v or "XEON" in v or "CELERON" in v or "PENTIUM" in v,
            "APPLE": lambda v: "APPLE" in v or "M1" in v or "M2" in v or "M3" in v,
            "ARM": lambda v: "ARM" in v or "AARCH" in v,
            "IGPU": lambda v: self._is_integrated_gpu(v),
            "DGPU": lambda v: self._is_dedicated_gpu(v),
            "WINDOWS": lambda v: "WINDOWS" in v,
            "LINUX": lambda v: "LINUX" in v,
            "MAC": lambda v: "DARWIN" in v or "MAC" in v or "OSX" in v,
            "UNIX": lambda v: "LINUX" in v or "DARWIN" in v or "BSD" in v or "UNIX" in v,
            "64BIT": lambda v: "64" in v or "X86_64" in v or "AMD64" in v or "ARM64" in v,
            "32BIT": lambda v: "32" in v or "X86" in v or "I386" in v or "I686" in v,
            "LOW_RAM": lambda v: self._is_low_ram(),
            "HIGH_RAM": lambda v: self._is_high_ram(),
            "LAPTOP": lambda v: self._is_laptop(),
            "DESKTOP": lambda v: not self._is_laptop(),
            "SSD": lambda v: self._has_ssd(),
            "HDD": lambda v: self._has_hdd(),
            "NVME": lambda v: "NVME" in v,
        }
        
        checker = type_checks.get(type_name)
        if checker:
            return checker(value_upper)
        
        # Fallback: simple substring match
        return type_name in value_upper
    
    def get_all(self) -> Dict[str, str]:
        """Get all available system information as a dictionary"""
        components = [
            "CPU", "RAM", "OS", "GPU", "ARCH", "DISK", "HOSTNAME",
            "PYTHON", "CORES", "THREADS", "FREQUENCY", "UPTIME",
            "PLATFORM", "KERNEL", "MANUFACTURER", "MODEL"
        ]
        
        result = {}
        for comp in components:
            try:
                result[comp] = self.identify(comp)
            except:
                result[comp] = "N/A"
        
        return result
    
    def get_summary(self) -> str:
        """Get a human-readable summary of the system"""
        info = self.get_all()
        
        summary = f"""
╔══════════════════════════════════════════════════════════════╗
║                    SYSTEM INFORMATION                        ║
╠══════════════════════════════════════════════════════════════╣
║ OS:           {info.get('OS', 'N/A'):<47}║
║ Platform:     {info.get('PLATFORM', 'N/A'):<47}║
║ Hostname:     {info.get('HOSTNAME', 'N/A'):<47}║
║ Manufacturer: {info.get('MANUFACTURER', 'N/A'):<47}║
║ Model:        {info.get('MODEL', 'N/A'):<47}║
╠══════════════════════════════════════════════════════════════╣
║ CPU:          {info.get('CPU', 'N/A'):<47}║
║ Cores:        {info.get('CORES', 'N/A'):<47}║
║ Threads:      {info.get('THREADS', 'N/A'):<47}║
║ Frequency:    {info.get('FREQUENCY', 'N/A'):<47}║
║ Architecture: {info.get('ARCH', 'N/A'):<47}║
╠══════════════════════════════════════════════════════════════╣
║ GPU:          {info.get('GPU', 'N/A'):<47}║
║ RAM:          {info.get('RAM', 'N/A'):<47}║
║ Disk:         {info.get('DISK', 'N/A'):<47}║
╠══════════════════════════════════════════════════════════════╣
║ Python:       {info.get('PYTHON', 'N/A'):<47}║
║ Uptime:       {info.get('UPTIME', 'N/A'):<47}║
╚══════════════════════════════════════════════════════════════╝
"""
        return summary
    
    # ==================== CPU Information ====================
    
    def _get_cpu(self) -> str:
        """Get CPU model name"""
        if HAS_CPUINFO:
            try:
                info = cpuinfo.get_cpu_info()
                return info.get('brand_raw', 'Unknown CPU')
            except:
                pass
        
        if self._is_windows:
            # Try WMI first (best method)
            if HAS_WMI:
                try:
                    c = wmi.WMI()
                    for processor in c.Win32_Processor():
                        return processor.Name.strip()
                except:
                    pass
            
            # Try PowerShell (works on all modern Windows)
            try:
                output = subprocess.check_output(
                    ['powershell', '-Command', 'Get-CimInstance Win32_Processor | Select-Object -ExpandProperty Name'],
                    stderr=subprocess.DEVNULL,
                    timeout=5
                )
                result = output.decode().strip()
                if result:
                    return result
            except:
                pass
            
            # Try wmic (deprecated but still on some systems)
            try:
                output = subprocess.check_output(
                    "wmic cpu get name", 
                    shell=True, 
                    stderr=subprocess.DEVNULL,
                    timeout=5
                )
                result = output.decode().split('\n')[1].strip()
                if result:
                    return result
            except:
                pass
            
            # Try registry (last resort)
            try:
                import winreg
                key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, 
                                    r"HARDWARE\DESCRIPTION\System\CentralProcessor\0")
                cpu_name = winreg.QueryValueEx(key, "ProcessorNameString")[0]
                winreg.CloseKey(key)
                return cpu_name.strip()
            except:
                pass
                
        elif self._is_linux:
            try:
                with open('/proc/cpuinfo', 'r') as f:
                    for line in f:
                        if 'model name' in line:
                            return line.split(':')[1].strip()
            except:
                pass
        elif self._is_mac:
            try:
                output = subprocess.check_output(['sysctl', '-n', 'machdep.cpu.brand_string'])
                return output.decode().strip()
            except:
                pass
        
        return platform.processor() or "Unknown CPU"
    
    def _get_cores(self) -> str:
        """Get number of physical CPU cores"""
        if HAS_PSUTIL:
            return str(psutil.cpu_count(logical=False) or "N/A")
        return str(os.cpu_count() or "N/A")
    
    def _get_threads(self) -> str:
        """Get number of logical CPU threads"""
        if HAS_PSUTIL:
            return str(psutil.cpu_count(logical=True) or "N/A")
        return str(os.cpu_count() or "N/A")
    
    def _get_frequency(self) -> str:
        """Get CPU frequency"""
        if HAS_PSUTIL:
            try:
                freq = psutil.cpu_freq()
                if freq:
                    return f"{freq.current:.2f} MHz (Max: {freq.max:.2f} MHz)"
            except:
                pass
        return "N/A"
    
    def _get_cpu_load(self) -> str:
        """Get current CPU load percentage"""
        if HAS_PSUTIL:
            try:
                return f"{psutil.cpu_percent(interval=1)}%"
            except:
                pass
        return "N/A"
    
    def _get_temperature(self) -> str:
        """Get CPU temperature (if available)"""
        if HAS_PSUTIL and hasattr(psutil, "sensors_temperatures"):
            try:
                temps = psutil.sensors_temperatures()
                if temps:
                    for name, entries in temps.items():
                        if entries:
                            return f"{entries[0].current}°C"
            except:
                pass
        return "N/A"
    
    # ==================== RAM Information ====================
    
    def _get_ram(self) -> str:
        """Get total RAM in GB"""
        if HAS_PSUTIL:
            try:
                ram_bytes = psutil.virtual_memory().total
                ram_gb = ram_bytes / (1024 ** 3)
                return f"{ram_gb:.2f} GB"
            except:
                pass
        return "N/A"
    
    def _get_memory_used(self) -> str:
        """Get used RAM"""
        if HAS_PSUTIL:
            try:
                mem = psutil.virtual_memory()
                used_gb = mem.used / (1024 ** 3)
                return f"{used_gb:.2f} GB ({mem.percent}%)"
            except:
                pass
        return "N/A"
    
    def _get_memory_free(self) -> str:
        """Get free RAM"""
        if HAS_PSUTIL:
            try:
                mem = psutil.virtual_memory()
                free_gb = mem.available / (1024 ** 3)
                return f"{free_gb:.2f} GB"
            except:
                pass
        return "N/A"
    
    def _get_swap(self) -> str:
        """Get swap memory info"""
        if HAS_PSUTIL:
            try:
                swap = psutil.swap_memory()
                total_gb = swap.total / (1024 ** 3)
                used_gb = swap.used / (1024 ** 3)
                return f"{used_gb:.2f} / {total_gb:.2f} GB ({swap.percent}%)"
            except:
                pass
        return "N/A"
    
    def _is_low_ram(self) -> bool:
        """Check if system has low RAM (< 8GB)"""
        if HAS_PSUTIL:
            try:
                ram_gb = psutil.virtual_memory().total / (1024 ** 3)
                return ram_gb < 8
            except:
                pass
        return False
    
    def _is_high_ram(self) -> bool:
        """Check if system has high RAM (>= 16GB)"""
        if HAS_PSUTIL:
            try:
                ram_gb = psutil.virtual_memory().total / (1024 ** 3)
                return ram_gb >= 16
            except:
                pass
        return False
    
    # ==================== GPU Information ====================
    
    def _get_gpu(self) -> str:
        """Get GPU model name"""
        if self._is_windows:
            return self._get_gpu_windows()
        elif self._is_linux:
            return self._get_gpu_linux()
        elif self._is_mac:
            return self._get_gpu_mac()
        return "Unknown GPU"
    
    def _get_gpu_windows(self) -> str:
        """Get GPU on Windows"""
        # Try WMI first (best method)
        if HAS_WMI:
            try:
                c = wmi.WMI()
                for gpu in c.Win32_VideoController():
                    return gpu.Name.strip()
            except:
                pass
        
        # Try PowerShell (works on all modern Windows)
        try:
            output = subprocess.check_output(
                ['powershell', '-Command', 
                 'Get-CimInstance Win32_VideoController | Select-Object -ExpandProperty Name'],
                stderr=subprocess.DEVNULL,
                timeout=5
            )
            result = output.decode().strip().split('\n')[0]
            if result:
                return result
        except:
            pass
        
        # Try wmic (deprecated but still on some systems)
        try:
            output = subprocess.check_output(
                "wmic path win32_VideoController get name", 
                shell=True,
                stderr=subprocess.DEVNULL,
                timeout=5
            )
            lines = output.decode().split('\n')
            if len(lines) > 1 and lines[1].strip():
                return lines[1].strip()
        except:
            pass
        
        # Try DirectX diagnostic tool
        try:
            output = subprocess.check_output(
                ['powershell', '-Command', 
                 'Get-ItemProperty "HKLM:\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\\VideoController\\*" | Select-Object -ExpandProperty DriverDesc'],
                stderr=subprocess.DEVNULL,
                timeout=5
            )
            result = output.decode().strip().split('\n')[0]
            if result:
                return result
        except:
            pass
        
        return "Unknown GPU"
    
    def _get_gpu_linux(self) -> str:
        """Get GPU on Linux"""
        try:
            # Try lspci first
            output = subprocess.check_output(['lspci'], stderr=subprocess.DEVNULL)
            for line in output.decode().split('\n'):
                if 'VGA' in line or '3D' in line:
                    parts = line.split(': ')
                    if len(parts) > 1:
                        return parts[1].strip()
        except:
            pass
        
        try:
            # Try nvidia-smi
            output = subprocess.check_output(['nvidia-smi', '--query-gpu=name', '--format=csv,noheader'], 
                                           stderr=subprocess.DEVNULL)
            return output.decode().strip()
        except:
            pass
        
        return "Unknown GPU"
    
    def _get_gpu_mac(self) -> str:
        """Get GPU on macOS"""
        try:
            output = subprocess.check_output(['system_profiler', 'SPDisplaysDataType'])
            lines = output.decode().split('\n')
            for i, line in enumerate(lines):
                if 'Chipset Model:' in line:
                    return line.split(':')[1].strip()
        except:
            pass
        return "Unknown GPU"
    
    def _is_integrated_gpu(self, gpu_name: str) -> bool:
        """Check if GPU is integrated"""
        integrated_keywords = ['INTEL', 'UHD', 'IRIS', 'VEGA', 'INTEGRATED', 'HD GRAPHICS']
        gpu_upper = gpu_name.upper()
        return any(kw in gpu_upper for kw in integrated_keywords)
    
    def _is_dedicated_gpu(self, gpu_name: str) -> bool:
        """Check if GPU is dedicated"""
        dedicated_keywords = ['NVIDIA', 'GEFORCE', 'RTX', 'GTX', 'RADEON RX', 'RADEON PRO']
        gpu_upper = gpu_name.upper()
        return any(kw in gpu_upper for kw in dedicated_keywords)
    
    # ==================== OS Information ====================
    
    def _get_os(self) -> str:
        """Get operating system name"""
        return platform.system()
    
    def _get_platform_detailed(self) -> str:
        """Get detailed platform information"""
        return platform.platform()
    
    def _get_kernel(self) -> str:
        """Get kernel version"""
        return platform.release()
    
    def _get_distribution(self) -> str:
        """Get Linux distribution name"""
        if self._is_linux:
            try:
                with open('/etc/os-release', 'r') as f:
                    for line in f:
                        if line.startswith('PRETTY_NAME='):
                            return line.split('=')[1].strip().strip('"')
            except:
                pass
        return "N/A"
    
    def _get_arch(self) -> str:
        """Get system architecture"""
        return platform.machine()
    
    # ==================== Storage Information ====================
    
    def _get_disk(self) -> str:
        """Get disk space information"""
        if HAS_PSUTIL:
            try:
                disk = psutil.disk_usage('/')
                total_gb = disk.total / (1024 ** 3)
                used_gb = disk.used / (1024 ** 3)
                free_gb = disk.free / (1024 ** 3)
                return f"{used_gb:.2f} / {total_gb:.2f} GB used ({disk.percent}%), {free_gb:.2f} GB free"
            except:
                pass
        return "N/A"
    
    def _has_ssd(self) -> bool:
        """Check if system has SSD"""
        if self._is_linux:
            try:
                output = subprocess.check_output(['lsblk', '-d', '-o', 'name,rota'])
                return '0' in output.decode()
            except:
                pass
        return False
    
    def _has_hdd(self) -> bool:
        """Check if system has HDD"""
        if self._is_linux:
            try:
                output = subprocess.check_output(['lsblk', '-d', '-o', 'name,rota'])
                return '1' in output.decode()
            except:
                pass
        return False
    
    # ==================== Network Information ====================
    
    def _get_network(self) -> str:
        """Get network interfaces"""
        if HAS_PSUTIL:
            try:
                addrs = psutil.net_if_addrs()
                return ", ".join(addrs.keys())
            except:
                pass
        return "N/A"
    
    def _get_hostname(self) -> str:
        """Get system hostname"""
        return platform.node()
    
    def _get_mac_address(self) -> str:
        """Get MAC address of primary network interface"""
        if HAS_PSUTIL:
            try:
                addrs = psutil.net_if_addrs()
                for interface, addresses in addrs.items():
                    for addr in addresses:
                        if addr.family == psutil.AF_LINK:
                            return addr.address
            except:
                pass
        return "N/A"
    
    def _get_ip_address(self) -> str:
        """Get local IP address"""
        if HAS_PSUTIL:
            try:
                addrs = psutil.net_if_addrs()
                for interface, addresses in addrs.items():
                    if interface == 'lo' or interface.startswith('lo'):
                        continue
                    for addr in addresses:
                        if addr.family == 2:  # AF_INET
                            return addr.address
            except:
                pass
        return "N/A"
    
    def _get_public_ip(self) -> str:
        """Get public IP address (requires internet)"""
        try:
            import urllib.request
            response = urllib.request.urlopen('https://api.ipify.org', timeout=5)
            return response.read().decode('utf8')
        except:
            return "N/A"
    
    def _get_wifi_status(self) -> str:
        """Check WiFi connection status"""
        if self._is_windows:
            try:
                output = subprocess.check_output(['netsh', 'wlan', 'show', 'interfaces'])
                return "Connected" if "connected" in output.decode().lower() else "Disconnected"
            except:
                pass
        elif self._is_linux:
            try:
                output = subprocess.check_output(['iwconfig'])
                return "Connected" if "ESSID" in output.decode() else "Disconnected"
            except:
                pass
        return "N/A"
    
    # ==================== System Details ====================
    
    def _get_username(self) -> str:
        """Get current username"""
        return os.getlogin() if hasattr(os, 'getlogin') else os.environ.get('USER', 'N/A')
    
    def _get_python_version(self) -> str:
        """Get Python version"""
        return sys.version.split()[0]
    
    def _get_uptime(self) -> str:
        """Get system uptime"""
        if HAS_PSUTIL:
            try:
                boot_time = psutil.boot_time()
                uptime_seconds = psutil.time.time() - boot_time
                days = int(uptime_seconds // 86400)
                hours = int((uptime_seconds % 86400) // 3600)
                minutes = int((uptime_seconds % 3600) // 60)
                return f"{days}d {hours}h {minutes}m"
            except:
                pass
        return "N/A"
    
    def _get_boot_time(self) -> str:
        """Get system boot time"""
        if HAS_PSUTIL:
            try:
                from datetime import datetime
                boot_time = psutil.boot_time()
                return datetime.fromtimestamp(boot_time).strftime("%Y-%m-%d %H:%M:%S")
            except:
                pass
        return "N/A"
    
    def _get_timezone(self) -> str:
        """Get system timezone"""
        try:
            import time
            return time.tzname[0]
        except:
            return "N/A"
    
    def _get_locale(self) -> str:
        """Get system locale"""
        try:
            import locale
            return locale.getdefaultlocale()[0] or "N/A"
        except:
            return "N/A"
    
    def _get_process_count(self) -> str:
        """Get number of running processes"""
        if HAS_PSUTIL:
            try:
                return str(len(psutil.pids()))
            except:
                pass
        return "N/A"
    
    # ==================== Hardware Details ====================
    
    def _get_motherboard(self) -> str:
        """Get motherboard information"""
        if self._is_windows:
            # Try WMI first
            if HAS_WMI:
                try:
                    c = wmi.WMI()
                    for board in c.Win32_BaseBoard():
                        return f"{board.Manufacturer} {board.Product}"
                except:
                    pass
            
            # Try PowerShell
            try:
                output = subprocess.check_output(
                    ['powershell', '-Command', 
                     'Get-CimInstance Win32_BaseBoard | Select-Object Manufacturer,Product | Format-List'],
                    stderr=subprocess.DEVNULL,
                    timeout=5
                )
                lines = output.decode().strip().split('\n')
                manufacturer = ""
                product = ""
                for line in lines:
                    if 'Manufacturer' in line:
                        manufacturer = line.split(':', 1)[1].strip()
                    elif 'Product' in line:
                        product = line.split(':', 1)[1].strip()
                if manufacturer and product:
                    return f"{manufacturer} {product}"
            except:
                pass
            
            # Try wmic (fallback)
            try:
                output = subprocess.check_output(
                    "wmic baseboard get manufacturer,product",
                    shell=True,
                    stderr=subprocess.DEVNULL,
                    timeout=5
                )
                lines = output.decode().split('\n')
                if len(lines) > 1:
                    return lines[1].strip()
            except:
                pass
                
        elif self._is_linux:
            try:
                with open('/sys/devices/virtual/dmi/id/board_name', 'r') as f:
                    return f.read().strip()
            except:
                pass
        return "N/A"
    
    def _get_bios(self) -> str:
        """Get BIOS information"""
        if self._is_windows:
            # Try WMI first
            if HAS_WMI:
                try:
                    c = wmi.WMI()
                    for bios in c.Win32_BIOS():
                        return f"{bios.Manufacturer} {bios.Version}"
                except:
                    pass
            
            # Try PowerShell
            try:
                output = subprocess.check_output(
                    ['powershell', '-Command', 
                     'Get-CimInstance Win32_BIOS | Select-Object Manufacturer,Version | Format-List'],
                    stderr=subprocess.DEVNULL,
                    timeout=5
                )
                lines = output.decode().strip().split('\n')
                manufacturer = ""
                version = ""
                for line in lines:
                    if 'Manufacturer' in line:
                        manufacturer = line.split(':', 1)[1].strip()
                    elif 'Version' in line:
                        version = line.split(':', 1)[1].strip()
                if manufacturer and version:
                    return f"{manufacturer} {version}"
            except:
                pass
            
            # Try wmic (fallback)
            try:
                output = subprocess.check_output(
                    "wmic bios get manufacturer,version",
                    shell=True,
                    stderr=subprocess.DEVNULL,
                    timeout=5
                )
                lines = output.decode().split('\n')
                if len(lines) > 1:
                    return lines[1].strip()
            except:
                pass
                
        elif self._is_linux:
            try:
                with open('/sys/devices/virtual/dmi/id/bios_version', 'r') as f:
                    return f.read().strip()
            except:
                pass
        return "N/A"
    
    def _get_manufacturer(self) -> str:
        """Get system manufacturer"""
        if self._is_windows:
            # Try WMI first
            if HAS_WMI:
                try:
                    c = wmi.WMI()
                    for system in c.Win32_ComputerSystem():
                        return system.Manufacturer
                except:
                    pass
            
            # Try PowerShell
            try:
                output = subprocess.check_output(
                    ['powershell', '-Command', 
                     'Get-CimInstance Win32_ComputerSystem | Select-Object -ExpandProperty Manufacturer'],
                    stderr=subprocess.DEVNULL,
                    timeout=5
                )
                result = output.decode().strip()
                if result:
                    return result
            except:
                pass
            
            # Try wmic (fallback)
            try:
                output = subprocess.check_output(
                    "wmic computersystem get manufacturer",
                    shell=True,
                    stderr=subprocess.DEVNULL,
                    timeout=5
                )
                result = output.decode().split('\n')[1].strip()
                if result:
                    return result
            except:
                pass
                
        elif self._is_linux:
            try:
                with open('/sys/devices/virtual/dmi/id/sys_vendor', 'r') as f:
                    return f.read().strip()
            except:
                pass
        return "N/A"
    
    def _get_model(self) -> str:
        """Get system model"""
        if self._is_windows:
            # Try WMI first
            if HAS_WMI:
                try:
                    c = wmi.WMI()
                    for system in c.Win32_ComputerSystem():
                        return system.Model
                except:
                    pass
            
            # Try PowerShell
            try:
                output = subprocess.check_output(
                    ['powershell', '-Command', 
                     'Get-CimInstance Win32_ComputerSystem | Select-Object -ExpandProperty Model'],
                    stderr=subprocess.DEVNULL,
                    timeout=5
                )
                result = output.decode().strip()
                if result:
                    return result
            except:
                pass
            
            # Try wmic (fallback)
            try:
                output = subprocess.check_output(
                    "wmic computersystem get model",
                    shell=True,
                    stderr=subprocess.DEVNULL,
                    timeout=5
                )
                result = output.decode().split('\n')[1].strip()
                if result:
                    return result
            except:
                pass
                
        elif self._is_linux:
            try:
                with open('/sys/devices/virtual/dmi/id/product_name', 'r') as f:
                    return f.read().strip()
            except:
                pass
        return "N/A"
    
    def _get_serial(self) -> str:
        """Get system serial number"""
        if self._is_windows:
            # Try WMI first
            if HAS_WMI:
                try:
                    c = wmi.WMI()
                    for bios in c.Win32_BIOS():
                        return bios.SerialNumber
                except:
                    pass
            
            # Try PowerShell
            try:
                output = subprocess.check_output(
                    ['powershell', '-Command', 
                     'Get-CimInstance Win32_BIOS | Select-Object -ExpandProperty SerialNumber'],
                    stderr=subprocess.DEVNULL,
                    timeout=5
                )
                result = output.decode().strip()
                if result:
                    return result
            except:
                pass
            
            # Try wmic (fallback)
            try:
                output = subprocess.check_output(
                    "wmic bios get serialnumber",
                    shell=True,
                    stderr=subprocess.DEVNULL,
                    timeout=5
                )
                result = output.decode().split('\n')[1].strip()
                if result:
                    return result
            except:
                pass
                
        return "N/A (Requires Admin)"
    
    def _get_uuid(self) -> str:
        """Get system UUID"""
        if self._is_linux:
            try:
                with open('/sys/class/dmi/id/product_uuid', 'r') as f:
                    return f.read().strip()
            except:
                pass
        return "N/A"
    
    def _get_battery(self) -> str:
        """Get battery information"""
        if HAS_PSUTIL and hasattr(psutil, "sensors_battery"):
            try:
                battery = psutil.sensors_battery()
                if battery:
                    plugged = "Plugged In" if battery.power_plugged else "On Battery"
                    return f"{battery.percent}% ({plugged})"
            except:
                pass
        return "N/A (Desktop or No Battery)"
    
    def _is_laptop(self) -> bool:
        """Check if system is a laptop"""
        if HAS_PSUTIL and hasattr(psutil, "sensors_battery"):
            try:
                return psutil.sensors_battery() is not None
            except:
                pass
        return False
    
    # ==================== Display Information ====================
    
    def _get_screen(self) -> str:
        """Get screen information"""
        if self._is_windows:
            try:
                import ctypes
                user32 = ctypes.windll.user32
                width = user32.GetSystemMetrics(0)
                height = user32.GetSystemMetrics(1)
                return f"{width}x{height}"
            except:
                pass
        elif self._is_linux:
            try:
                output = subprocess.check_output(['xrandr'])
                for line in output.decode().split('\n'):
                    if ' connected' in line:
                        return line.split()[0]
            except:
                pass
        return "N/A"
    
    def _get_resolution(self) -> str:
        """Get screen resolution"""
        return self._get_screen()
    
    # ==================== Graphics APIs ====================
    
    def _get_vulkan(self) -> str:
        """Check Vulkan support"""
        try:
            if self._is_windows:
                result = subprocess.run(['vulkaninfo'], capture_output=True, timeout=5)
                return "Supported" if result.returncode == 0 else "Not Supported"
            elif self._is_linux:
                result = subprocess.run(['vulkaninfo'], capture_output=True, timeout=5)
                return "Supported" if result.returncode == 0 else "Not Supported"
        except:
            pass
        return "Unknown"
    
    def _get_opengl(self) -> str:
        """Get OpenGL version"""
        if self._is_linux:
            try:
                output = subprocess.check_output(['glxinfo', '-B'])
                for line in output.decode().split('\n'):
                    if 'OpenGL version' in line:
                        return line.split(':')[1].strip()
            except:
                pass
        return "N/A"
    
    def _get_directx(self) -> str:
        """Get DirectX version (Windows only)"""
        if self._is_windows:
            try:
                output = subprocess.check_output(['dxdiag', '/t', 'dxdiag_output.txt'])
                # This is complex, simplified response
                return "Available (Windows)"
            except:
                pass
        return "N/A (Not Windows)"
    
    def _get_cuda(self) -> str:
        """Check CUDA support"""
        try:
            output = subprocess.check_output(['nvidia-smi'], stderr=subprocess.DEVNULL)
            for line in output.decode().split('\n'):
                if 'CUDA Version' in line:
                    return line.split('CUDA Version:')[1].strip().split()[0]
        except:
            pass
        return "Not Available"
    
    def _get_opencl(self) -> str:
        """Check OpenCL support"""
        try:
            output = subprocess.check_output(['clinfo'], stderr=subprocess.DEVNULL)
            return "Supported" if output else "Not Supported"
        except:
            pass
        return "Unknown"
    
    # ==================== Development Tools ====================
    
    def _get_visual_studio(self) -> str:
        """Check Visual Studio installation"""
        if self._is_windows:
            vs_paths = [
                r"C:\Program Files\Microsoft Visual Studio",
                r"C:\Program Files (x86)\Microsoft Visual Studio"
            ]
            for path in vs_paths:
                if os.path.exists(path):
                    versions = []
                    try:
                        for year in os.listdir(path):
                            if year.isdigit():
                                versions.append(year)
                    except:
                        pass
                    if versions:
                        return f"Installed ({', '.join(sorted(versions))})"
            return "Not Installed"
        return "N/A (Not Windows)"
    
    def _get_vscode(self) -> str:
        """Check Visual Studio Code installation"""
        if self._is_windows:
            vscode_paths = [
                r"C:\Program Files\Microsoft VS Code\Code.exe",
                r"C:\Program Files (x86)\Microsoft VS Code\Code.exe",
                os.path.expandvars(r"%LOCALAPPDATA%\Programs\Microsoft VS Code\Code.exe"),
            ]
            for path in vscode_paths:
                if os.path.exists(path):
                    return f"Installed ({path})"
            
            # Try command line
            try:
                result = subprocess.run(['code', '--version'], 
                                      capture_output=True, 
                                      timeout=3,
                                      stderr=subprocess.DEVNULL)
                if result.returncode == 0:
                    version = result.stdout.decode().split('\n')[0]
                    return f"Installed (v{version})"
            except:
                pass
                
            return "Not Installed"
            
        elif self._is_linux:
            # Try command first
            try:
                result = subprocess.run(['code', '--version'], 
                                      capture_output=True, 
                                      timeout=3,
                                      stderr=subprocess.DEVNULL)
                if result.returncode == 0:
                    version = result.stdout.decode().split('\n')[0]
                    return f"Installed (v{version})"
            except:
                pass
            
            # Check common paths
            vscode_paths = [
                '/usr/bin/code',
                '/usr/local/bin/code',
                '/snap/bin/code',
                os.path.expanduser('~/.local/bin/code'),
            ]
            for path in vscode_paths:
                if os.path.exists(path):
                    return f"Installed ({path})"
            
            return "Not Installed"
            
        elif self._is_mac:
            # Try command first
            try:
                result = subprocess.run(['code', '--version'], 
                                      capture_output=True, 
                                      timeout=3,
                                      stderr=subprocess.DEVNULL)
                if result.returncode == 0:
                    version = result.stdout.decode().split('\n')[0]
                    return f"Installed (v{version})"
            except:
                pass
            
            # Check Applications folder
            vscode_path = "/Applications/Visual Studio Code.app"
            if os.path.exists(vscode_path):
                return f"Installed ({vscode_path})"
            
            return "Not Installed"
        
        return "N/A"
    
    def _get_installed_apps(self) -> str:
        """Get list of major installed applications"""
        apps = []
        
        if self._is_windows:
            # Common applications to check
            common_apps = {
                "Chrome": [
                    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
                ],
                "Firefox": [
                    r"C:\Program Files\Mozilla Firefox\firefox.exe",
                    r"C:\Program Files (x86)\Mozilla Firefox\firefox.exe",
                ],
                "Edge": [
                    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                ],
                "VS Code": [
                    r"C:\Program Files\Microsoft VS Code\Code.exe",
                    os.path.expandvars(r"%LOCALAPPDATA%\Programs\Microsoft VS Code\Code.exe"),
                ],
                "Visual Studio": [
                    r"C:\Program Files\Microsoft Visual Studio",
                    r"C:\Program Files (x86)\Microsoft Visual Studio",
                ],
                "Git": [
                    r"C:\Program Files\Git\cmd\git.exe",
                    r"C:\Program Files (x86)\Git\cmd\git.exe",
                ],
                "Node.js": [
                    r"C:\Program Files\nodejs\node.exe",
                    r"C:\Program Files (x86)\nodejs\node.exe",
                ],
                "Python": [
                    r"C:\Python310\python.exe",
                    r"C:\Program Files\Python310\python.exe",
                    os.path.expandvars(r"%LOCALAPPDATA%\Programs\Python"),
                ],
                "Docker": [
                    r"C:\Program Files\Docker\Docker\Docker Desktop.exe",
                ],
                "Slack": [
                    os.path.expandvars(r"%LOCALAPPDATA%\slack\slack.exe"),
                ],
                "Discord": [
                    os.path.expandvars(r"%LOCALAPPDATA%\Discord\Discord.exe"),
                ],
                "Spotify": [
                    os.path.expandvars(r"%APPDATA%\Spotify\Spotify.exe"),
                ],
                "Steam": [
                    r"C:\Program Files (x86)\Steam\steam.exe",
                    r"C:\Program Files\Steam\steam.exe",
                ],
            }
            
            for app_name, paths in common_apps.items():
                for path in paths:
                    try:
                        if os.path.exists(path):
                            apps.append(app_name)
                            break
                    except:
                        pass
        
        elif self._is_linux:
            # Check common Linux apps
            common_commands = [
                "chrome", "chromium", "firefox", "code", "git", 
                "docker", "node", "npm", "python3", "java",
                "slack", "discord", "spotify", "vlc", "gimp"
            ]
            
            for cmd in common_commands:
                try:
                    result = subprocess.run(['which', cmd], 
                                          capture_output=True, 
                                          timeout=1,
                                          stderr=subprocess.DEVNULL)
                    if result.returncode == 0:
                        apps.append(cmd)
                except:
                    pass
        
        elif self._is_mac:
            # Check macOS Applications folder
            apps_dir = "/Applications"
            if os.path.exists(apps_dir):
                try:
                    for item in os.listdir(apps_dir):
                        if item.endswith('.app'):
                            apps.append(item.replace('.app', ''))
                except:
                    pass
        
        if apps:
            return f"{len(apps)} apps: " + ", ".join(apps[:20])
        return "N/A"
    
    def check_app(self, app_name: str) -> str:
        """
        Check if a specific application is installed.
        Enhanced to search Windows Registry, Start Menu, and AppData.
        
        Args:
            app_name: Name of the app to check (e.g., "Chrome", "VS Code", "Git")
            
        Returns:
            Installation status and path
        """
        app_name_lower = app_name.lower().strip()
        
        if self._is_windows:
            # 1. Check common app locations first
            app_paths = {
                "chrome": [
                    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
                ],
                "firefox": [
                    r"C:\Program Files\Mozilla Firefox\firefox.exe",
                    r"C:\Program Files (x86)\Mozilla Firefox\firefox.exe",
                ],
                "vscode": [
                    r"C:\Program Files\Microsoft VS Code\Code.exe",
                    os.path.expandvars(r"%LOCALAPPDATA%\Programs\Microsoft VS Code\Code.exe"),
                ],
                "vs code": [
                    r"C:\Program Files\Microsoft VS Code\Code.exe",
                    os.path.expandvars(r"%LOCALAPPDATA%\Programs\Microsoft VS Code\Code.exe"),
                ],
                "git": [
                    r"C:\Program Files\Git\cmd\git.exe",
                    r"C:\Program Files (x86)\Git\cmd\git.exe",
                ],
                "node": [
                    r"C:\Program Files\nodejs\node.exe",
                    r"C:\Program Files (x86)\nodejs\node.exe",
                ],
                "python": [
                    r"C:\Python310\python.exe",
                    r"C:\Program Files\Python310\python.exe",
                    os.path.expandvars(r"%LOCALAPPDATA%\Programs\Python"),
                ],
                "docker": [
                    r"C:\Program Files\Docker\Docker\Docker Desktop.exe",
                ],
                "notepad++": [
                    r"C:\Program Files\Notepad++\notepad++.exe",
                    r"C:\Program Files (x86)\Notepad++\notepad++.exe",
                ],
                "slack": [
                    os.path.expandvars(r"%LOCALAPPDATA%\slack\slack.exe"),
                ],
                "discord": [
                    os.path.expandvars(r"%LOCALAPPDATA%\Discord\Discord.exe"),
                ],
                "spotify": [
                    os.path.expandvars(r"%APPDATA%\Spotify\Spotify.exe"),
                ],
                "steam": [
                    r"C:\Program Files (x86)\Steam\steam.exe",
                    r"C:\Program Files\Steam\steam.exe",
                ],
                "vlc": [
                    r"C:\Program Files\VideoLAN\VLC\vlc.exe",
                    r"C:\Program Files (x86)\VideoLAN\VLC\vlc.exe",
                ],
            }
            
            paths = app_paths.get(app_name_lower, [])
            for path in paths:
                try:
                    if os.path.exists(path):
                        return f"Installed: {path}"
                except:
                    pass
            
            # 2. Search in Program Files
            program_files = [
                r"C:\Program Files",
                r"C:\Program Files (x86)",
            ]
            
            for pf in program_files:
                if os.path.exists(pf):
                    try:
                        for folder in os.listdir(pf):
                            if app_name_lower in folder.lower():
                                folder_path = os.path.join(pf, folder)
                                # Try to find .exe
                                for root, dirs, files in os.walk(folder_path):
                                    for file in files:
                                        if file.lower().endswith('.exe') and app_name_lower in file.lower():
                                            return f"Installed: {os.path.join(root, file)}"
                                # If no exe found but folder exists
                                return f"Installed: {folder_path}"
                    except:
                        pass
            
            # 3. Search in LocalAppData
            localappdata = os.path.expandvars(r"%LOCALAPPDATA%")
            if os.path.exists(localappdata):
                try:
                    for folder in os.listdir(localappdata):
                        if app_name_lower in folder.lower():
                            folder_path = os.path.join(localappdata, folder)
                            # Try to find .exe
                            for root, dirs, files in os.walk(folder_path):
                                for file in files:
                                    if file.lower().endswith('.exe') and app_name_lower in file.lower():
                                        return f"Installed: {os.path.join(root, file)}"
                            return f"Installed: {folder_path}"
                except:
                    pass
            
            # 4. Search in AppData
            appdata = os.path.expandvars(r"%APPDATA%")
            if os.path.exists(appdata):
                try:
                    for folder in os.listdir(appdata):
                        if app_name_lower in folder.lower():
                            folder_path = os.path.join(appdata, folder)
                            for root, dirs, files in os.walk(folder_path):
                                for file in files:
                                    if file.lower().endswith('.exe') and app_name_lower in file.lower():
                                        return f"Installed: {os.path.join(root, file)}"
                            return f"Installed: {folder_path}"
                except:
                    pass
            
            # 5. Check Windows Registry (installed programs)
            try:
                import winreg
                registry_paths = [
                    r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall",
                    r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall",
                ]
                
                for reg_path in registry_paths:
                    try:
                        key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, reg_path)
                        for i in range(winreg.QueryInfoKey(key)[0]):
                            try:
                                subkey_name = winreg.EnumKey(key, i)
                                subkey = winreg.OpenKey(key, subkey_name)
                                
                                try:
                                    display_name = winreg.QueryValueEx(subkey, "DisplayName")[0]
                                    if app_name_lower in display_name.lower():
                                        try:
                                            install_location = winreg.QueryValueEx(subkey, "InstallLocation")[0]
                                            winreg.CloseKey(subkey)
                                            winreg.CloseKey(key)
                                            return f"Installed: {install_location}"
                                        except:
                                            winreg.CloseKey(subkey)
                                            return f"Installed: {display_name}"
                                except:
                                    pass
                                
                                winreg.CloseKey(subkey)
                            except:
                                continue
                        winreg.CloseKey(key)
                    except:
                        continue
            except:
                pass
            
            # 6. Try to find via 'where' command
            try:
                result = subprocess.run(['where', app_name], 
                                      capture_output=True, 
                                      timeout=3,
                                      stderr=subprocess.DEVNULL)
                if result.returncode == 0:
                    path = result.stdout.decode().strip().split('\n')[0]
                    return f"Installed: {path}"
            except:
                pass
        
        else:
            # Linux/Mac - check via which
            try:
                result = subprocess.run(['which', app_name], 
                                      capture_output=True, 
                                      timeout=3,
                                      stderr=subprocess.DEVNULL)
                if result.returncode == 0:
                    path = result.stdout.decode().strip()
                    return f"Installed: {path}"
            except:
                pass
        
        return f"Not Found: {app_name}"
    
    def _get_openblas(self) -> str:
        """Check OpenBLAS installation"""
        try:
            import numpy as np
            config = np.__config__.show()
            if 'openblas' in str(config).lower():
                return "Available"
        except:
            pass
        return "Not Available"
    
    def _get_compiler(self) -> str:
        """Get available C/C++ compiler"""
        compilers = ['gcc', 'clang', 'cl']
        for compiler in compilers:
            try:
                output = subprocess.check_output([compiler, '--version'], stderr=subprocess.DEVNULL)
                return output.decode().split('\n')[0]
            except:
                continue
        return "No C/C++ compiler found"
    
    # ==================== Virtualization & Containers ====================
    
    def _get_virtualization(self) -> str:
        """Check if running in a virtual machine"""
        if self._is_linux:
            try:
                output = subprocess.check_output(['systemd-detect-virt'])
                virt = output.decode().strip()
                return virt if virt != 'none' else "Bare Metal"
            except:
                pass
        return "Unknown"
    
    def _get_container(self) -> str:
        """Check if running in a container"""
        if os.path.exists('/.dockerenv'):
            return "Docker"
        try:
            with open('/proc/1/cgroup', 'r') as f:
                if 'docker' in f.read():
                    return "Docker"
        except:
            pass
        return "No"
    
    def _get_docker(self) -> str:
        """Check Docker installation"""
        try:
            output = subprocess.check_output(['docker', '--version'])
            return output.decode().strip()
        except:
            return "Not Installed"
    
    # ==================== Peripherals ====================
    
    def _get_usb_devices(self) -> str:
        """Get USB devices"""
        if self._is_linux:
            try:
                output = subprocess.check_output(['lsusb'])
                devices = output.decode().split('\n')
                return f"{len([d for d in devices if d.strip()])} devices"
            except:
                pass
        return "N/A"
    
    def _get_pci_devices(self) -> str:
        """Get PCI devices"""
        if self._is_linux:
            try:
                output = subprocess.check_output(['lspci'])
                devices = output.decode().split('\n')
                return f"{len([d for d in devices if d.strip()])} devices"
            except:
                pass
        return "N/A"
    
    def _get_bluetooth(self) -> str:
        """Get Bluetooth status"""
        if self._is_linux:
            try:
                output = subprocess.check_output(['hcitool', 'dev'])
                return "Available" if 'hci' in output.decode() else "Not Available"
            except:
                pass
        return "N/A"
    
    def _get_audio(self) -> str:
        """Get audio devices"""
        if self._is_linux:
            try:
                output = subprocess.check_output(['aplay', '-l'])
                cards = [line for line in output.decode().split('\n') if 'card' in line]
                return f"{len(cards)} audio device(s)"
            except:
                pass
        return "N/A"
    
    def _get_webcam(self) -> str:
        """Check webcam availability"""
        if self._is_linux:
            video_devices = [f for f in os.listdir('/dev') if f.startswith('video')]
            return f"{len(video_devices)} camera(s)" if video_devices else "None"
        return "N/A"
    
    def _get_printers(self) -> str:
        """Get printer information"""
        if self._is_linux:
            try:
                output = subprocess.check_output(['lpstat', '-p'])
                printers = output.decode().split('\n')
                return f"{len([p for p in printers if p.strip()])} printer(s)"
            except:
                pass
        return "N/A"
    
    # ==================== Desktop Environment ====================
    
    def _get_shell(self) -> str:
        """Get current shell"""
        return os.environ.get('SHELL', 'N/A')
    
    def _get_terminal(self) -> str:
        """Get terminal emulator"""
        return os.environ.get('TERM', 'N/A')
    
    def _get_desktop_environment(self) -> str:
        """Get desktop environment"""
        de = os.environ.get('DESKTOP_SESSION') or os.environ.get('XDG_CURRENT_DESKTOP')
        return de or "N/A"
    
    def _get_window_manager(self) -> str:
        """Get window manager"""
        if self._is_linux:
            try:
                output = subprocess.check_output(['wmctrl', '-m'])
                for line in output.decode().split('\n'):
                    if 'Name:' in line:
                        return line.split(':')[1].strip()
            except:
                pass
        return "N/A"
    
    def _get_theme(self) -> str:
        """Get system theme"""
        return os.environ.get('GTK_THEME', 'N/A')
    
    def _get_fans(self) -> str:
        """Get fan information"""
        if HAS_PSUTIL and hasattr(psutil, "sensors_fans"):
            try:
                fans = psutil.sensors_fans()
                if fans:
                    total_fans = sum(len(entries) for entries in fans.values())
                    return f"{total_fans} fan(s) detected"
            except:
                pass
        return "N/A"
    
    def _detect_app(self, app_name: str = None) -> str:
        """
        UNIVERSAL APP/SDK DETECTOR
        Detects ANY application, SDK, tool, or software on the system.
        
        This is the magic method that makes the system module truly universal.
        It tries multiple detection strategies to find anything you ask for.
        """
        if app_name is None:
            return "No app specified"
        
        app_name = app_name.strip()
        app_lower = app_name.lower().replace('_', ' ').replace('-', ' ')
        
        # Known SDK and tool patterns
        sdk_patterns = {
            'vulkan sdk': {
                'env_vars': ['VULKAN_SDK', 'VK_SDK_PATH'],
                'paths_win': [
                    r'C:\VulkanSDK',
                    os.path.expandvars(r'%VULKAN_SDK%'),
                ],
                'paths_linux': ['/usr/local/VulkanSDK', '/opt/vulkan', '~/VulkanSDK'],
                'commands': ['vulkaninfo', 'glslangValidator'],
            },
            'cuda': {
                'env_vars': ['CUDA_PATH', 'CUDA_HOME'],
                'paths_win': [r'C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA'],
                'paths_linux': ['/usr/local/cuda', '/opt/cuda'],
                'commands': ['nvcc', 'nvidia-smi'],
            },
            'android sdk': {
                'env_vars': ['ANDROID_SDK_ROOT', 'ANDROID_HOME'],
                'paths_win': [os.path.expandvars(r'%LOCALAPPDATA%\Android\Sdk')],
                'paths_linux': ['~/Android/Sdk', '/opt/android-sdk'],
                'commands': ['adb', 'sdkmanager'],
            },
            'java jdk': {
                'env_vars': ['JAVA_HOME'],
                'commands': ['java', 'javac'],
            },
            '.net': {
                'commands': ['dotnet'],
            },
            'rust': {
                'env_vars': ['CARGO_HOME'],
                'commands': ['cargo', 'rustc'],
            },
            'go': {
                'env_vars': ['GOROOT', 'GOPATH'],
                'commands': ['go'],
            },
            'cmake': {
                'commands': ['cmake'],
            },
            'ninja': {
                'commands': ['ninja'],
            },
            'gradle': {
                'commands': ['gradle'],
            },
            'maven': {
                'commands': ['mvn'],
            },
        }
        
        # Check if it matches known SDK patterns
        for sdk_name, patterns in sdk_patterns.items():
            if sdk_name in app_lower or app_lower in sdk_name:
                # Check environment variables
                if 'env_vars' in patterns:
                    for env_var in patterns['env_vars']:
                        value = os.environ.get(env_var)
                        if value and os.path.exists(value):
                            return f"Installed: {value} (via {env_var})"
                
                # Check common paths
                paths = []
                if self._is_windows and 'paths_win' in patterns:
                    paths = patterns['paths_win']
                elif (self._is_linux or self._is_mac) and 'paths_linux' in patterns:
                    paths = patterns['paths_linux']
                
                for path in paths:
                    expanded = os.path.expanduser(os.path.expandvars(path))
                    if os.path.exists(expanded):
                        return f"Installed: {expanded}"
                
                # Check commands
                if 'commands' in patterns:
                    for cmd in patterns['commands']:
                        try:
                            if self._is_windows:
                                result = subprocess.run(['where', cmd],
                                                      capture_output=True,
                                                      timeout=3,
                                                      stderr=subprocess.DEVNULL)
                            else:
                                result = subprocess.run(['which', cmd],
                                                      capture_output=True,
                                                      timeout=3,
                                                      stderr=subprocess.DEVNULL)
                            
                            if result.returncode == 0:
                                path = result.stdout.decode().strip().split('\n')[0]
                                return f"Installed: {path}"
                        except:
                            pass
                
                return f"Not Found: {app_name}"
        
        # If not a known SDK, try as regular app using check_app
        return self.check_app(app_name)


# Create singleton instance
system = SystemInfo()


# Convenience alias for backwards compatibility
def is_func(value: str, type_name: str) -> bool:
    """Alias for system.is_type()"""
    return system.is_type(value, type_name)


# Quick test function
def test():
    """Run a quick test of the system module"""
    print(system.get_summary())
    
    print("\n" + "="*60)
    print("TESTING SPECIFIC QUERIES")
    print("="*60)
    
    tests = [
        "CPU", "RAM", "GPU", "OS", "ARCH", "DISK", "PYTHON",
        "CORES", "THREADS", "UPTIME", "HOSTNAME", "BATTERY",
        "VULKAN", "CUDA", "VISUAL_STUDIO"
    ]
    
    for component in tests:
        result = system.identify(component)
        print(f"{component:20s}: {result}")
    
    print("\n" + "="*60)
    print("TESTING TYPE CHECKS")
    print("="*60)
    
    gpu = system.identify("GPU")
    print(f"GPU: {gpu}")
    print(f"Is NVIDIA?: {system.is_type(gpu, 'NVIDIA')}")
    print(f"Is AMD?: {system.is_type(gpu, 'AMD')}")
    print(f"Is Intel?: {system.is_type(gpu, 'INTEL')}")
    print(f"Is iGPU?: {system.is_type(gpu, 'iGPU')}")
    print(f"Is dGPU?: {system.is_type(gpu, 'dGPU')}")
    
    print(f"\nIs Low RAM?: {system.is_type('', 'LOW_RAM')}")
    print(f"Is Laptop?: {system.is_type('', 'LAPTOP')}")


if __name__ == "__main__":
    test()