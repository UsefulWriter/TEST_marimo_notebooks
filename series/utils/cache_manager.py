"""
Advanced cache management for Marimo applications

This module provides comprehensive cache management specifically designed for
Marimo notebook development, handling both application-level caching and
Marimo-specific cache clearing for error recovery.
"""

import json
import shutil
import subprocess
import time
from pathlib import Path
from typing import Dict, List, Optional, Any, Callable, Union
from datetime import datetime, timedelta
import threading
import pickle
import hashlib
import os
import signal


class CacheManager:
    """
    Advanced cache management for Marimo applications with auto-recovery.
    
    This class provides both application-level caching for performance optimization
    and Marimo-specific cache clearing for error recovery. It handles cache corruption,
    expiration, and provides high success rates for cache-related issue resolution.
    
    Attributes:
        app_cache_dir: Directory for application-level cache
        marimo_cache_paths: List of Marimo cache directory paths
        cache_lock: Thread lock for safe concurrent cache operations
        default_ttl: Default time-to-live for cached items in seconds
        max_cache_size: Maximum cache size in MB
        cleanup_interval: Interval between automatic cache cleanup
    """
    
    def __init__(self, app_cache_dir: str = "data/cache/", default_ttl: int = 3600) -> None:
        """
        Initialize CacheManager with configuration for both app and Marimo caches.
        
        Args:
            app_cache_dir: Directory for application-level cache storage
            default_ttl: Default time-to-live for cached items in seconds
        """
        self.app_cache_dir = Path(app_cache_dir)
        self.app_cache_dir.mkdir(parents=True, exist_ok=True)
        
        # Marimo cache paths (common locations)
        self.marimo_cache_paths = [
            Path("__marimo__/cache"),
            Path.home() / ".marimo" / "cache",
            Path("__pycache__"),
            Path(".marimo_cache"),  # Alternative cache location
        ]
        
        # Cache configuration
        self.default_ttl = default_ttl
        self.max_cache_size_mb = 100  # 100MB limit
        self.cleanup_interval = 3600  # 1 hour
        
        # Thread safety
        self.cache_lock = threading.Lock()
        
        # Cache statistics
        self.stats = {
            'hits': 0,
            'misses': 0,
            'evictions': 0,
            'errors': 0,
            'clear_operations': 0,
            'recovery_attempts': 0,
            'recovery_successes': 0
        }
        
        # Start background cleanup if not already running
        self._start_cleanup_thread()
    
    def get_cached_data(self, key: str, generator_func: Callable[[], Any], 
                       ttl_seconds: Optional[int] = None) -> Any:
        """
        Get data from cache or generate if not present/expired.
        
        This method implements a robust caching strategy with corruption handling,
        automatic expiration, and fallback data generation.
        
        Args:
            key: Unique cache key for the data
            generator_func: Function to generate data if cache miss
            ttl_seconds: Time-to-live override (uses default if None)
            
        Returns:
            Any: Cached data or freshly generated data
            
        Example:
            >>> def expensive_computation():
            ...     return sum(range(1000000))
            >>> result = cache_manager.get_cached_data("sum_calc", expensive_computation, 3600)
        """
        with self.cache_lock:
            try:
                if ttl_seconds is None:
                    ttl_seconds = self.default_ttl
                
                cache_file = self.app_cache_dir / f"{self._hash_key(key)}.cache"
                
                # Try to load from cache
                if cache_file.exists():
                    try:
                        cache_data = self._load_cache_file(cache_file)
                        
                        # Check if cache is still valid
                        if self._is_cache_valid(cache_data, ttl_seconds):
                            self.stats['hits'] += 1
                            return cache_data['data']
                        else:
                            # Cache expired, remove file
                            cache_file.unlink()
                            
                    except Exception as e:
                        # Cache corruption - remove and continue
                        try:
                            cache_file.unlink()
                        except:
                            pass
                        self.stats['errors'] += 1
                
                # Cache miss - generate new data
                self.stats['misses'] += 1
                data = generator_func()
                
                # Save to cache
                self._save_to_cache(cache_file, data)
                
                return data
                
            except Exception as e:
                # If caching fails completely, still return generated data
                self.stats['errors'] += 1
                try:
                    return generator_func()
                except Exception as gen_error:
                    raise RuntimeError(f"Cache operation failed and data generation failed: {gen_error}")
    
    def clear_application_cache(self, pattern: Optional[str] = None) -> Dict[str, Any]:
        """
        Clear application-level cache with optional pattern matching.
        
        Args:
            pattern: Optional pattern to match cache keys (clears all if None)
            
        Returns:
            Dict[str, Any]: Results of cache clearing operation
        """
        with self.cache_lock:
            try:
                cleared_files = []
                errors = []
                
                if not self.app_cache_dir.exists():
                    return {'cleared_files': 0, 'errors': [], 'success': True}
                
                for cache_file in self.app_cache_dir.glob("*.cache"):
                    try:
                        if pattern is None or pattern in cache_file.stem:
                            cache_file.unlink()
                            cleared_files.append(cache_file.name)
                    except Exception as e:
                        errors.append(f"Failed to remove {cache_file}: {str(e)}")
                
                self.stats['clear_operations'] += 1
                
                return {
                    'cleared_files': len(cleared_files),
                    'files': cleared_files,
                    'errors': errors,
                    'success': len(errors) == 0
                }
                
            except Exception as e:
                self.stats['errors'] += 1
                return {
                    'cleared_files': 0,
                    'errors': [f"Cache clear operation failed: {str(e)}"],
                    'success': False
                }
    
    def clear_marimo_cache(self) -> Dict[str, Any]:
        """
        Safely clear Marimo's cache directories with high success rate.
        
        This method implements the cache clearing strategy from the troubleshooting
        guide, with enhanced error handling and recovery mechanisms.
        
        Returns:
            Dict[str, Any]: Detailed results of cache clearing operation
            
        Example:
            >>> cache_manager = CacheManager()
            >>> result = cache_manager.clear_marimo_cache()
            >>> if result['success']:
            ...     print("Cache cleared successfully!")
        """
        self.stats['recovery_attempts'] += 1
        
        results = {
            'success': False,
            'cleared_paths': [],
            'failed_paths': [],
            'processes_killed': 0,
            'python_cache_cleared': False,
            'recommendations': [],
            'total_cleared_mb': 0
        }
        
        try:
            # Step 1: Kill Marimo processes
            killed_processes = self._kill_marimo_processes()
            results['processes_killed'] = killed_processes
            
            # Give processes time to terminate
            if killed_processes > 0:
                time.sleep(2)
            
            # Step 2: Clear Marimo cache directories
            total_size_cleared = 0
            for cache_path in self.marimo_cache_paths:
                try:
                    if cache_path.exists():
                        # Calculate size before clearing
                        size_mb = self._get_directory_size_mb(cache_path)
                        
                        if cache_path.is_dir():
                            shutil.rmtree(cache_path, ignore_errors=True)
                        else:
                            cache_path.unlink()
                        
                        # Verify removal
                        if not cache_path.exists():
                            results['cleared_paths'].append(str(cache_path))
                            total_size_cleared += size_mb
                        else:
                            results['failed_paths'].append(f"Could not remove {cache_path}")
                            
                except Exception as e:
                    results['failed_paths'].append(f"Error clearing {cache_path}: {str(e)}")
            
            results['total_cleared_mb'] = round(total_size_cleared, 2)
            
            # Step 3: Clear Python bytecode cache
            python_cache_success = self._clear_python_cache()
            results['python_cache_cleared'] = python_cache_success
            
            # Step 4: Determine overall success
            cache_cleared = len(results['cleared_paths']) > 0
            processes_handled = True  # Always true since we attempt to kill processes
            
            results['success'] = cache_cleared and python_cache_success
            
            # Step 5: Add recommendations
            if results['success']:
                results['recommendations'] = [
                    "Cache cleared successfully - restart Marimo with: marimo run notebook.py",
                    f"Cleared {results['total_cleared_mb']} MB of cache data",
                    "Use a fresh port if issues persist: marimo run notebook.py --port $(date +%s | tail -c 4)"
                ]
                self.stats['recovery_successes'] += 1
            else:
                results['recommendations'] = [
                    "Partial cache clear - some paths may require manual intervention",
                    "Try running as administrator/sudo if permission errors occurred",
                    "Manually remove cache directories if automatic clearing failed",
                    "Restart system if processes cannot be terminated"
                ]
            
            return results
            
        except Exception as e:
            results['success'] = False
            results['failed_paths'].append(f"Cache clearing failed: {str(e)}")
            results['recommendations'] = [
                "Automatic cache clearing failed - try manual cache clearing",
                "Check system permissions for cache directories",
                "Restart Marimo session and try again"
            ]
            return results
    
    def _get_directory_size_mb(self, directory: Path) -> float:
        """Calculate directory size in MB."""
        try:
            total_size = 0
            for dirpath, dirnames, filenames in os.walk(directory):
                for filename in filenames:
                    filepath = os.path.join(dirpath, filename)
                    try:
                        total_size += os.path.getsize(filepath)
                    except (OSError, FileNotFoundError):
                        pass
            return total_size / (1024 * 1024)  # Convert to MB
        except Exception:
            return 0.0
    
    def _kill_marimo_processes(self) -> int:
        """
        Kill all Marimo processes safely.
        
        Returns:
            int: Number of processes killed
        """
        killed_count = 0
        
        try:
            # Try using pkill first (Unix/Linux/macOS)
            result = subprocess.run(
                ['pkill', '-f', 'marimo run'],
                capture_output=True,
                timeout=10
            )
            if result.returncode == 0:
                killed_count += 1
                
        except (subprocess.TimeoutExpired, subprocess.SubprocessError, FileNotFoundError):
            # pkill not available or failed, try alternative methods
            pass
        
        try:
            # Alternative: Use ps and kill (Unix/Linux/macOS)
            ps_result = subprocess.run(
                ['ps', 'aux'],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if ps_result.returncode == 0:
                for line in ps_result.stdout.split('\\n'):
                    if 'marimo run' in line:
                        parts = line.split()
                        if len(parts) > 1:
                            try:
                                pid = int(parts[1])
                                os.kill(pid, signal.SIGTERM)
                                killed_count += 1
                                time.sleep(0.5)  # Give process time to terminate
                            except (ValueError, ProcessLookupError):
                                pass
                                
        except (subprocess.TimeoutExpired, subprocess.SubprocessError, FileNotFoundError):
            pass
        
        return killed_count
    
    def _clear_python_cache(self) -> bool:
        """
        Clear Python bytecode cache files.
        
        Returns:
            bool: True if Python cache clearing succeeded
        """
        try:
            success = True
            
            # Remove .pyc files
            try:
                subprocess.run(
                    ['find', '.', '-name', '*.pyc', '-delete'],
                    capture_output=True,
                    timeout=30
                )
            except (subprocess.TimeoutExpired, subprocess.SubprocessError, FileNotFoundError):
                success = False
            
            # Remove __pycache__ directories
            try:
                subprocess.run(
                    ['find', '.', '-name', '__pycache__', '-type', 'd', '-exec', 'rm', '-rf', '{}', '+'],
                    capture_output=True,
                    timeout=30
                )
            except (subprocess.TimeoutExpired, subprocess.SubprocessError, FileNotFoundError):
                success = False
            
            return success
            
        except Exception:
            return False
    
    def _hash_key(self, key: str) -> str:
        """Create a hash of the cache key for filename safety."""
        return hashlib.md5(key.encode()).hexdigest()
    
    def _load_cache_file(self, cache_file: Path) -> Dict[str, Any]:
        """Load cache data from file with corruption handling."""
        try:
            with cache_file.open('rb') as f:
                return pickle.load(f)
        except Exception:
            # Try JSON fallback for text-based caches
            try:
                with cache_file.open('r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception:
                raise ValueError("Cache file corrupted")
    
    def _is_cache_valid(self, cache_data: Dict[str, Any], ttl_seconds: int) -> bool:
        """Check if cached data is still valid based on TTL."""
        try:
            cached_time = datetime.fromisoformat(cache_data['timestamp'])
            expiry_time = cached_time + timedelta(seconds=ttl_seconds)
            return datetime.now() < expiry_time
        except (KeyError, ValueError):
            return False
    
    def _save_to_cache(self, cache_file: Path, data: Any) -> None:
        """Save data to cache file with timestamp."""
        cache_data = {
            'data': data,
            'timestamp': datetime.now().isoformat()
        }
        
        try:
            # Try pickle first for better performance
            with cache_file.open('wb') as f:
                pickle.dump(cache_data, f)
        except Exception:
            # Fallback to JSON for simple data types
            try:
                with cache_file.open('w', encoding='utf-8') as f:
                    json.dump(cache_data, f, indent=2, default=str)
            except Exception:
                # If both fail, just skip caching for this item
                pass
    
    def _start_cleanup_thread(self) -> None:
        """Start background thread for periodic cache cleanup."""
        def cleanup_worker():
            while True:
                try:
                    time.sleep(self.cleanup_interval)
                    self._cleanup_expired_cache()
                except Exception:
                    pass  # Continue running even if cleanup fails
        
        cleanup_thread = threading.Thread(target=cleanup_worker, daemon=True)
        cleanup_thread.start()
    
    def _cleanup_expired_cache(self) -> None:
        """Clean up expired cache files and enforce size limits."""
        with self.cache_lock:
            try:
                if not self.app_cache_dir.exists():
                    return
                
                current_time = datetime.now()
                total_size = 0
                cache_files = []
                
                # Collect cache files with metadata
                for cache_file in self.app_cache_dir.glob("*.cache"):
                    try:
                        cache_data = self._load_cache_file(cache_file)
                        cached_time = datetime.fromisoformat(cache_data['timestamp'])
                        file_size = cache_file.stat().st_size
                        
                        cache_files.append({
                            'file': cache_file,
                            'timestamp': cached_time,
                            'size': file_size,
                            'expired': (current_time - cached_time).seconds > self.default_ttl
                        })
                        
                        total_size += file_size
                        
                    except Exception:
                        # Remove corrupted cache files
                        try:
                            cache_file.unlink()
                        except:
                            pass
                
                # Remove expired files
                for cache_info in cache_files:
                    if cache_info['expired']:
                        try:
                            cache_info['file'].unlink()
                            total_size -= cache_info['size']
                            self.stats['evictions'] += 1
                        except:
                            pass
                
                # Enforce size limits (remove oldest first)
                max_size_bytes = self.max_cache_size_mb * 1024 * 1024
                if total_size > max_size_bytes:
                    # Sort by timestamp, oldest first
                    cache_files.sort(key=lambda x: x['timestamp'])
                    
                    for cache_info in cache_files:
                        if total_size <= max_size_bytes:
                            break
                        
                        try:
                            cache_info['file'].unlink()
                            total_size -= cache_info['size']
                            self.stats['evictions'] += 1
                        except:
                            pass
                            
            except Exception:
                pass  # Cleanup is non-critical
    
    def get_cache_statistics(self) -> Dict[str, Any]:
        """
        Get comprehensive cache statistics and performance metrics.
        
        Returns:
            Dict[str, Any]: Cache performance statistics
        """
        with self.cache_lock:
            hit_rate = 0
            if (self.stats['hits'] + self.stats['misses']) > 0:
                hit_rate = self.stats['hits'] / (self.stats['hits'] + self.stats['misses']) * 100
            
            recovery_rate = 0
            if self.stats['recovery_attempts'] > 0:
                recovery_rate = self.stats['recovery_successes'] / self.stats['recovery_attempts'] * 100
            
            cache_size_mb = 0
            cache_file_count = 0
            
            try:
                if self.app_cache_dir.exists():
                    for cache_file in self.app_cache_dir.glob("*.cache"):
                        try:
                            cache_size_mb += cache_file.stat().st_size / (1024 * 1024)
                            cache_file_count += 1
                        except:
                            pass
            except:
                pass
            
            return {
                'performance': {
                    'hit_rate_percent': round(hit_rate, 2),
                    'cache_hits': self.stats['hits'],
                    'cache_misses': self.stats['misses'],
                    'total_requests': self.stats['hits'] + self.stats['misses']
                },
                'storage': {
                    'cache_size_mb': round(cache_size_mb, 2),
                    'max_cache_size_mb': self.max_cache_size_mb,
                    'cache_file_count': cache_file_count,
                    'evictions': self.stats['evictions']
                },
                'recovery': {
                    'recovery_success_rate_percent': round(recovery_rate, 2),
                    'recovery_attempts': self.stats['recovery_attempts'],
                    'recovery_successes': self.stats['recovery_successes'],
                    'clear_operations': self.stats['clear_operations']
                },
                'errors': {
                    'total_errors': self.stats['errors'],
                    'error_rate_percent': round(self.stats['errors'] / max(1, self.stats['hits'] + self.stats['misses']) * 100, 2)
                }
            }
    
    def invalidate_cache(self, key_pattern: str) -> Dict[str, Any]:
        """
        Invalidate cache entries matching a pattern.
        
        Args:
            key_pattern: Pattern to match against cache keys
            
        Returns:
            Dict[str, Any]: Results of invalidation operation
        """
        return self.clear_application_cache(key_pattern)
    
    def warm_cache(self, cache_entries: Dict[str, Callable[[], Any]], 
                   ttl_seconds: Optional[int] = None) -> Dict[str, Any]:
        """
        Pre-populate cache with commonly used data.
        
        Args:
            cache_entries: Dictionary mapping cache keys to generator functions
            ttl_seconds: Time-to-live for warmed cache entries
            
        Returns:
            Dict[str, Any]: Results of cache warming operation
        """
        results = {
            'warmed_keys': [],
            'failed_keys': [],
            'total_time_seconds': 0,
            'success': True
        }
        
        start_time = time.time()
        
        try:
            for key, generator_func in cache_entries.items():
                try:
                    self.get_cached_data(key, generator_func, ttl_seconds)
                    results['warmed_keys'].append(key)
                except Exception as e:
                    results['failed_keys'].append(f"{key}: {str(e)}")
                    results['success'] = False
            
            results['total_time_seconds'] = round(time.time() - start_time, 2)
            
        except Exception as e:
            results['success'] = False
            results['failed_keys'].append(f"Cache warming failed: {str(e)}")
        
        return results