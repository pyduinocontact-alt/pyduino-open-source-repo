"""
files.py - Blazingly Fast File Search Module
Part of the system.py library
"""

import os
import fnmatch
import threading
from pathlib import Path
from typing import List, Dict, Optional, Callable
import time


class FileSearch:
    """Fast file searching with multiple methods"""
    
    def __init__(self):
        self._index = {}
        self._indexing = False
        
    def search(self, 
               pattern: str, 
               path: str = None, 
               max_results: int = 100,
               case_sensitive: bool = False) -> List[str]:
        """
        Fast file search with pattern matching.
        
        Args:
            pattern: Search pattern (supports wildcards *, ?)
            path: Starting directory (default: user home or C:\)
            max_results: Maximum results to return
            case_sensitive: Case-sensitive search
            
        Returns:
            List of matching file paths
        """
        if path is None:
            path = os.path.expanduser("~")
        
        if not case_sensitive:
            pattern = pattern.lower()
        
        results = []
        count = 0
        
        try:
            for root, dirs, files in os.walk(path):
                # Skip hidden and system directories
                dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['node_modules', '__pycache__', 'venv', '.git']]
                
                for file in files:
                    if count >= max_results:
                        break
                    
                    filename = file if case_sensitive else file.lower()
                    
                    if fnmatch.fnmatch(filename, pattern):
                        results.append(os.path.join(root, file))
                        count += 1
                
                if count >= max_results:
                    break
        except (PermissionError, OSError):
            pass
        
        return results
    
    def find(self, 
             filename: str, 
             path: str = None,
             exact: bool = False,
             max_results: int = 50) -> List[str]:
        """
        Find files by name.
        
        Args:
            filename: File name to search for
            path: Starting directory
            exact: Exact match vs contains
            max_results: Maximum results
            
        Returns:
            List of matching file paths
        """
        if exact:
            pattern = filename.lower()
        else:
            pattern = f"*{filename.lower()}*"
        
        return self.search(pattern, path, max_results, case_sensitive=False)
    
    def find_by_extension(self, 
                          extension: str, 
                          path: str = None,
                          max_results: int = 100) -> List[str]:
        """
        Find files by extension.
        
        Args:
            extension: File extension (e.g., 'txt', '.py')
            path: Starting directory
            max_results: Maximum results
            
        Returns:
            List of matching file paths
        """
        if not extension.startswith('.'):
            extension = '.' + extension
        
        pattern = f"*{extension}"
        return self.search(pattern, path, max_results)
    
    def find_recent(self, 
                    hours: int = 24, 
                    path: str = None,
                    max_results: int = 50) -> List[Dict[str, any]]:
        """
        Find recently modified files.
        
        Args:
            hours: Number of hours to look back
            path: Starting directory
            max_results: Maximum results
            
        Returns:
            List of dicts with file info
        """
        if path is None:
            path = os.path.expanduser("~")
        
        cutoff_time = time.time() - (hours * 3600)
        results = []
        count = 0
        
        try:
            for root, dirs, files in os.walk(path):
                dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['node_modules', '__pycache__', 'venv', '.git']]
                
                for file in files:
                    if count >= max_results:
                        break
                    
                    filepath = os.path.join(root, file)
                    try:
                        mtime = os.path.getmtime(filepath)
                        if mtime > cutoff_time:
                            results.append({
                                'path': filepath,
                                'name': file,
                                'modified': time.ctime(mtime),
                                'size': os.path.getsize(filepath)
                            })
                            count += 1
                    except:
                        pass
                
                if count >= max_results:
                    break
        except (PermissionError, OSError):
            pass
        
        # Sort by modification time (newest first)
        results.sort(key=lambda x: x['modified'], reverse=True)
        return results
    
    def find_large(self, 
                   min_size_mb: float = 100, 
                   path: str = None,
                   max_results: int = 50) -> List[Dict[str, any]]:
        """
        Find large files.
        
        Args:
            min_size_mb: Minimum file size in MB
            path: Starting directory
            max_results: Maximum results
            
        Returns:
            List of dicts with file info
        """
        if path is None:
            path = os.path.expanduser("~")
        
        min_bytes = min_size_mb * 1024 * 1024
        results = []
        count = 0
        
        try:
            for root, dirs, files in os.walk(path):
                dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['node_modules', '__pycache__', 'venv', '.git']]
                
                for file in files:
                    if count >= max_results:
                        break
                    
                    filepath = os.path.join(root, file)
                    try:
                        size = os.path.getsize(filepath)
                        if size >= min_bytes:
                            results.append({
                                'path': filepath,
                                'name': file,
                                'size': size,
                                'size_mb': size / (1024 * 1024)
                            })
                            count += 1
                    except:
                        pass
                
                if count >= max_results:
                    break
        except (PermissionError, OSError):
            pass
        
        # Sort by size (largest first)
        results.sort(key=lambda x: x['size'], reverse=True)
        return results
    
    def quick_search(self, 
                     query: str, 
                     file_type: str = None) -> List[str]:
        """
        Quick search in common locations.
        
        Args:
            query: Search query
            file_type: Optional file type filter ('document', 'image', 'video', 'code')
            
        Returns:
            List of matching files
        """
        # Define common search locations
        home = os.path.expanduser("~")
        common_paths = []
        
        if os.name == 'nt':  # Windows
            common_paths = [
                os.path.join(home, 'Desktop'),
                os.path.join(home, 'Documents'),
                os.path.join(home, 'Downloads'),
                os.path.join(home, 'Pictures'),
                os.path.join(home, 'Videos'),
            ]
        else:  # Linux/Mac
            common_paths = [
                os.path.join(home, 'Desktop'),
                os.path.join(home, 'Documents'),
                os.path.join(home, 'Downloads'),
                os.path.join(home, 'Pictures'),
                os.path.join(home, 'Videos'),
            ]
        
        # Filter by file type
        extensions = []
        if file_type:
            type_map = {
                'document': ['*.pdf', '*.doc', '*.docx', '*.txt', '*.odt'],
                'image': ['*.jpg', '*.jpeg', '*.png', '*.gif', '*.bmp', '*.svg'],
                'video': ['*.mp4', '*.avi', '*.mkv', '*.mov', '*.wmv'],
                'code': ['*.py', '*.js', '*.java', '*.cpp', '*.c', '*.html', '*.css'],
                'audio': ['*.mp3', '*.wav', '*.flac', '*.m4a', '*.ogg'],
            }
            extensions = type_map.get(file_type.lower(), [])
        
        results = []
        pattern = f"*{query.lower()}*"
        
        for path in common_paths:
            if os.path.exists(path):
                if extensions:
                    for ext in extensions:
                        results.extend(self.search(ext, path, max_results=20))
                else:
                    results.extend(self.search(pattern, path, max_results=20))
        
        return results[:50]  # Limit total results
    
    def get_file_info(self, filepath: str) -> Dict[str, any]:
        """
        Get detailed information about a file.
        
        Args:
            filepath: Path to the file
            
        Returns:
            Dictionary with file information
        """
        try:
            stat = os.stat(filepath)
            return {
                'path': filepath,
                'name': os.path.basename(filepath),
                'size': stat.st_size,
                'size_mb': stat.st_size / (1024 * 1024),
                'created': time.ctime(stat.st_ctime),
                'modified': time.ctime(stat.st_mtime),
                'accessed': time.ctime(stat.st_atime),
                'extension': os.path.splitext(filepath)[1],
                'directory': os.path.dirname(filepath),
                'is_file': os.path.isfile(filepath),
                'is_dir': os.path.isdir(filepath),
                'exists': True
            }
        except Exception as e:
            return {
                'path': filepath,
                'error': str(e),
                'exists': False
            }


# Create singleton instance
files = FileSearch()


# Quick access functions
def search(pattern: str, path: str = None, max_results: int = 100) -> List[str]:
    """Quick file search"""
    return files.search(pattern, path, max_results)


def find(filename: str, path: str = None, max_results: int = 50) -> List[str]:
    """Quick file find"""
    return files.find(filename, path, max_results=max_results)


def find_by_extension(extension: str, path: str = None, max_results: int = 100) -> List[str]:
    """Find files by extension"""
    return files.find_by_extension(extension, path, max_results)


def find_recent(hours: int = 24, path: str = None, max_results: int = 50) -> List[Dict]:
    """Find recently modified files"""
    return files.find_recent(hours, path, max_results)


def find_large(min_size_mb: float = 100, path: str = None, max_results: int = 50) -> List[Dict]:
    """Find large files"""
    return files.find_large(min_size_mb, path, max_results)


def quick_search(query: str, file_type: str = None) -> List[str]:
    """Quick search in common locations"""
    return files.quick_search(query, file_type)


def info(filepath: str) -> Dict:
    """Get file information"""
    return files.get_file_info(filepath)


# Example usage
if __name__ == "__main__":
    print("🔍 File Search Module Test\n")
    
    # Search for Python files
    print("Searching for Python files...")
    results = find_by_extension('py', max_results=5)
    for r in results:
        print(f"  {r}")
    
    print("\nSearching for 'test' files...")
    results = find('test', max_results=5)
    for r in results:
        print(f"  {r}")
    
    print("\nRecent files (last 24 hours)...")
    results = find_recent(hours=24, max_results=5)
    for r in results:
        print(f"  {r['name']} - {r['modified']}")
    
    print("\nLarge files (>100MB)...")
    results = find_large(min_size_mb=100, max_results=5)
    for r in results:
        print(f"  {r['name']} - {r['size_mb']:.2f} MB")