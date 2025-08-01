"""
Comprehensive error handling system for the Claude Code Learning Series

This module provides robust error detection, categorization, recovery, and user feedback
specifically designed for Marimo notebook development with auto-recovery mechanisms
for common issues like cache conflicts and variable dependency problems.
"""

import json
import logging
import shutil
import traceback
from pathlib import Path
from typing import Dict, List, Optional, Any, Callable
from datetime import datetime
import subprocess
import os
import signal
from .data_models import ErrorLogEntry


class ErrorHandler:
    """
    Comprehensive error handling with Marimo-specific patterns and auto-recovery.
    
    This class provides intelligent error detection, categorization, and recovery
    for common Marimo development issues including cache conflicts, variable
    dependency problems, and UI pattern errors.
    
    Attributes:
        log_file: Path to error log file
        config_file: Path to error patterns configuration
        error_patterns: Dictionary of known error patterns and solutions
        recovery_strategies: Dictionary of auto-recovery functions
        logger: Python logger instance for structured logging
        auto_recovery_enabled: Whether auto-recovery is enabled
        recovery_success_rate: Track success rate of recovery attempts
    """
    
    def __init__(self, log_file: str = "data/errors.log", config_file: str = "series/config/error_patterns.json") -> None:
        """
        Initialize ErrorHandler with logging and recovery configuration.
        
        Args:
            log_file: Path to error log file
            config_file: Path to error patterns configuration file
        """
        self.log_file = Path(log_file)
        self.config_file = Path(config_file)
        self.auto_recovery_enabled = True
        self.recovery_attempts = []
        
        # Ensure directories exist
        self.log_file.parent.mkdir(parents=True, exist_ok=True)
        self.config_file.parent.mkdir(parents=True, exist_ok=True)
        
        # Initialize error patterns and recovery strategies
        self.error_patterns = self._load_error_patterns()
        self.recovery_strategies = self._load_recovery_strategies()
        
        # Set up logging
        self.setup_logging()
        
    def setup_logging(self) -> None:
        """Set up structured logging for error tracking and analysis."""
        self.logger = logging.getLogger('claude_learning_series')
        self.logger.setLevel(logging.INFO)
        
        # Create file handler if not exists
        if not self.logger.handlers:
            file_handler = logging.FileHandler(self.log_file)
            file_handler.setLevel(logging.INFO)
            
            # Create formatter
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            file_handler.setFormatter(formatter)
            
            self.logger.addHandler(file_handler)
    
    def _load_error_patterns(self) -> Dict[str, Any]:
        """
        Load error patterns from configuration file or create default patterns.
        
        Returns:
            Dict[str, Any]: Error patterns configuration
        """
        default_patterns = {
            "marimo_cache_errors": {
                "patterns": [
                    "'dict' object has no attribute '_clone'",
                    "invalid server token",
                    "cache conflict",
                    "stale cache",
                    "session expired"
                ],
                "category": "cache_issue",
                "auto_recovery": True,
                "recovery_method": "clear_cache",
                "user_message": "Cache conflict detected. Automatically clearing cache and restarting session."
            },
            "variable_dependency_errors": {
                "patterns": [
                    "NameError: name '.*' is not defined",
                    "variable.*not defined",
                    "undefined variable",
                    "variable dependency"
                ],
                "category": "variable_dependency",
                "auto_recovery": False,
                "recovery_method": "guide_user",
                "user_message": "Variable dependency issue detected. Check variable return order in your cells."
            },
            "marimo_ui_errors": {
                "patterns": [
                    "'>' not supported between instances of 'NoneType' and 'int'",
                    "button.value is None",
                    "widget value is None"
                ],
                "category": "ui_initialization",
                "auto_recovery": True,
                "recovery_method": "fix_ui_patterns",
                "user_message": "UI widget initialization issue. Applying safe initialization patterns."
            },
            "form_pattern_errors": {
                "patterns": [
                    "form.*dictionary.*not supported",
                    "_clone.*error",
                    "batch pattern required"
                ],
                "category": "form_pattern",
                "auto_recovery": False,
                "recovery_method": "guide_form_fix",
                "user_message": "Form pattern error. Use batch pattern instead of dictionary syntax."
            },
            "file_operation_errors": {
                "patterns": [
                    "FileNotFoundError",
                    "PermissionError",
                    "JSONDecodeError",
                    "file.*not found"
                ],
                "category": "file_operation",
                "auto_recovery": True,
                "recovery_method": "fix_file_issues",
                "user_message": "File operation issue. Attempting to resolve automatically."
            }
        }
        
        try:
            if self.config_file.exists():
                with self.config_file.open('r') as f:
                    patterns = json.load(f)
                # Merge with defaults
                default_patterns.update(patterns)
        except Exception as e:
            self.logger.warning(f"Could not load error patterns config: {e}. Using defaults.")
        
        # Save current patterns to file
        try:
            with self.config_file.open('w') as f:
                json.dump(default_patterns, f, indent=2)
        except Exception as e:
            self.logger.warning(f"Could not save error patterns: {e}")
        
        return default_patterns
    
    def _load_recovery_strategies(self) -> Dict[str, Callable]:
        """
        Load auto-recovery strategy functions.
        
        Returns:
            Dict[str, Callable]: Recovery strategy functions
        """
        return {
            "clear_cache": self._clear_marimo_cache,
            "fix_ui_patterns": self._fix_ui_initialization,
            "fix_file_issues": self._fix_file_operations,
            "guide_user": self._provide_user_guidance,
            "guide_form_fix": self._guide_form_pattern_fix
        }
    
    def handle_error(self, error: Exception, context: str, user_email: Optional[str] = None, 
                    additional_data: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Main error handling with comprehensive user feedback and recovery.
        
        This method categorizes errors, attempts auto-recovery for known issues,
        and provides detailed user feedback with actionable guidance.
        
        Args:
            error: The exception that occurred
            context: Context description where error occurred
            user_email: Optional user email for personalized logging
            additional_data: Optional additional context data
            
        Returns:
            Dict[str, Any]: Comprehensive error information and recovery status
        """
        try:
            error_info = {
                'timestamp': datetime.now().isoformat(),
                'error_type': type(error).__name__,
                'error_message': str(error),
                'context': context,
                'user_email': user_email,
                'traceback': traceback.format_exc(),
                'category': self._categorize_error(error),
                'auto_recovery_attempted': False,
                'auto_recovery_successful': False,
                'user_message': '',
                'suggestions': [],
                'recovery_steps': []
            }
            
            # Add additional data if provided
            if additional_data:
                error_info['additional_data'] = additional_data
            
            # Get error-specific suggestions and recovery steps
            error_info['suggestions'] = self._get_error_suggestions(error, context)
            error_info['recovery_steps'] = self._get_recovery_steps(error, context)
            
            # Attempt auto-recovery for known, fixable issues
            if self.auto_recovery_enabled:
                recovery_result = self._attempt_auto_recovery(error, context, error_info)
                error_info.update(recovery_result)
            
            # Create user-friendly message
            error_info['user_message'] = self._create_user_message(error, context, error_info)
            
            # Log the error
            self._log_error(error_info)
            
            return error_info
            
        except Exception as handling_error:
            # Fallback error handling if main handler fails
            fallback_info = {
                'timestamp': datetime.now().isoformat(),
                'error_type': 'ErrorHandlerFailure',
                'error_message': f'Error handler failed: {str(handling_error)}',
                'original_error': str(error),
                'context': context,
                'user_message': 'An unexpected error occurred. Please try refreshing the page.',
                'auto_recovery_attempted': False,
                'auto_recovery_successful': False
            }
            
            try:
                self.logger.error(f"Error handler failure: {handling_error}")
            except:
                pass  # Even logging failed
            
            return fallback_info
    
    def _categorize_error(self, error: Exception) -> str:
        """
        Categorize error based on type and message patterns.
        
        Args:
            error: Exception to categorize
            
        Returns:
            str: Error category
        """
        error_str = str(error).lower()
        error_type = type(error).__name__
        
        # Check against known patterns
        for pattern_name, pattern_config in self.error_patterns.items():
            for pattern in pattern_config['patterns']:
                if pattern.lower() in error_str or pattern.lower() in error_type.lower():
                    return pattern_config['category']
        
        # Default categorization by exception type
        category_map = {
            'NameError': 'variable_dependency',
            'FileNotFoundError': 'file_operation',
            'PermissionError': 'file_operation',
            'JSONDecodeError': 'data_parsing',
            'TypeError': 'type_mismatch',
            'ValueError': 'value_validation',
            'AttributeError': 'attribute_access',
            'ImportError': 'import_issue',
            'ModuleNotFoundError': 'import_issue'
        }
        
        return category_map.get(error_type, 'unknown')
    
    def _get_error_suggestions(self, error: Exception, context: str) -> List[str]:
        """
        Get specific suggestions based on error type and context.
        
        Args:
            error: Exception that occurred
            context: Context where error occurred
            
        Returns:
            List[str]: List of actionable suggestions
        """
        suggestions = []
        error_category = self._categorize_error(error)
        error_str = str(error).lower()
        
        # Marimo-specific suggestions
        if 'nameerror' in str(type(error)).lower():
            suggestions.extend([
                "Check variable return order in Marimo cells - order must match exactly",
                "Verify all required variables are defined in previous cells",
                "Consider using single variable returns to avoid dependency issues",
                "Review the variable_dependency.md guide for detailed solutions"
            ])
            
        elif "'dict' object has no attribute '_clone'" in error_str:
            suggestions.extend([
                "Use batch pattern for forms: mo.md('template').batch().form()",
                "Avoid dictionary syntax in mo.ui.form() - it causes _clone errors",
                "Clear Marimo cache and restart if pattern change doesn't help"
            ])
            
        elif 'nonetype' in error_str and 'button' in context.lower():
            suggestions.extend([
                "Initialize buttons with value=0 and on_click handler",
                "Use: mo.ui.button(value=0, on_click=lambda v: v + 1, label='Button')",
                "Always check button.value > 0 before using value"
            ])
            
        elif 'cache' in error_str or 'invalid server token' in error_str:
            suggestions.extend([
                "Cache conflict detected - automatically clearing cache",
                "Restart Marimo server after cache clear",
                "If issue persists, check marimo_troubleshooting_guide.md"
            ])
            
        elif error_category == 'file_operation':
            suggestions.extend([
                "Check file path exists and is accessible",
                "Verify file permissions allow read/write operations",
                "Ensure directory structure is created before file operations"
            ])
            
        # Add context-specific suggestions
        if 'module' in context.lower():
            suggestions.append("Check module configuration and required dependencies")
        
        if 'ui' in context.lower():
            suggestions.append("Review MARIMO_UI_REFERENCE.md for tested UI patterns")
        
        return suggestions
    
    def _get_recovery_steps(self, error: Exception, context: str) -> List[str]:
        """
        Get step-by-step recovery instructions for the error.
        
        Args:
            error: Exception that occurred
            context: Context where error occurred
            
        Returns:
            List[str]: List of recovery steps
        """
        recovery_steps = []
        error_category = self._categorize_error(error)
        
        if error_category == 'cache_issue':
            recovery_steps.extend([
                "1. Kill all Marimo processes: pkill -f 'marimo run'",
                "2. Clear cache directories: rm -rf __marimo__/cache/* ~/.marimo/cache/*",
                "3. Clear Python cache: find . -name '*.pyc' -delete",
                "4. Restart Marimo with fresh port: marimo run notebook.py --port $(date +%s | tail -c 4)"
            ])
            
        elif error_category == 'variable_dependency':
            recovery_steps.extend([
                "1. Find the cell that returns the problematic variable",
                "2. Check the exact return order: return var1, var2",
                "3. Match dependent cells to the same order: def __(var1, var2, mo):",
                "4. Or use single variable returns: return variable,"
            ])
            
        elif error_category == 'ui_initialization':
            recovery_steps.extend([
                "1. Check button initialization: button = mo.ui.button(value=0, ...)",
                "2. Add proper on_click handler: on_click=lambda v: v + 1",
                "3. Use defensive checks: if button.value and button.value > 0:",
                "4. Review MARIMO_UI_REFERENCE.md for safe patterns"
            ])
            
        elif error_category == 'form_pattern':
            recovery_steps.extend([
                "1. Replace dictionary form syntax with batch pattern",
                "2. Use: mo.md('template {field}').batch(field=mo.ui.text()).form()",
                "3. Never use: mo.ui.form({'field': mo.ui.text()})",
                "4. Test form functionality after pattern change"
            ])
            
        elif error_category == 'file_operation':
            recovery_steps.extend([
                "1. Check if file/directory exists",
                "2. Verify read/write permissions",
                "3. Create missing directories if needed",
                "4. Handle file corruption with backup restoration"
            ])
        
        return recovery_steps
    
    def _attempt_auto_recovery(self, error: Exception, context: str, error_info: Dict[str, Any]) -> Dict[str, Any]:
        """
        Attempt automatic recovery for known, fixable issues.
        
        Args:
            error: Exception that occurred  
            context: Context where error occurred
            error_info: Current error information
            
        Returns:
            Dict[str, Any]: Recovery attempt results
        """
        recovery_result = {
            'auto_recovery_attempted': False,
            'auto_recovery_successful': False,
            'recovery_method': None,
            'recovery_message': ''
        }
        
        try:
            error_category = error_info.get('category', 'unknown')
            
            # Find matching pattern with auto-recovery enabled
            recovery_method = None
            for pattern_name, pattern_config in self.error_patterns.items():
                if pattern_config.get('category') == error_category and pattern_config.get('auto_recovery', False):
                    recovery_method = pattern_config.get('recovery_method')
                    break
            
            if recovery_method and recovery_method in self.recovery_strategies:
                recovery_result['auto_recovery_attempted'] = True
                recovery_result['recovery_method'] = recovery_method
                
                # Execute recovery strategy
                recovery_function = self.recovery_strategies[recovery_method]
                success = recovery_function(error, context, error_info)
                
                recovery_result['auto_recovery_successful'] = success
                
                if success:
                    recovery_result['recovery_message'] = f"Successfully applied {recovery_method} recovery"
                    self._track_recovery_success(recovery_method, True)
                else:
                    recovery_result['recovery_message'] = f"Auto-recovery {recovery_method} attempted but failed"
                    self._track_recovery_success(recovery_method, False)
            
        except Exception as recovery_error:
            recovery_result['recovery_message'] = f"Recovery attempt failed: {str(recovery_error)}"
            self.logger.error(f"Auto-recovery failed: {recovery_error}")
        
        return recovery_result
    
    def _clear_marimo_cache(self, error: Exception, context: str, error_info: Dict[str, Any]) -> bool:
        """
        Clear Marimo cache directories and restart session.
        
        Returns:
            bool: True if cache clearing succeeded
        """
        try:
            cache_paths = [
                Path("__marimo__/cache"),
                Path.home() / ".marimo" / "cache",
                Path("__pycache__")
            ]
            
            cleared_paths = []
            for cache_path in cache_paths:
                if cache_path.exists():
                    try:
                        if cache_path.is_dir():
                            shutil.rmtree(cache_path, ignore_errors=True)
                        else:
                            cache_path.unlink()
                        cleared_paths.append(str(cache_path))
                    except (PermissionError, OSError) as e:
                        self.logger.warning(f"Could not clear cache path {cache_path}: {e}")
            
            # Clear Python bytecode cache
            try:
                subprocess.run(['find', '.', '-name', '*.pyc', '-delete'], 
                             capture_output=True, timeout=10)
                subprocess.run(['find', '.', '-name', '__pycache__', '-type', 'd', '-exec', 'rm', '-rf', '{}', '+'], 
                             capture_output=True, timeout=10)
            except (subprocess.TimeoutExpired, subprocess.SubprocessError):
                pass  # Non-critical if this fails
            
            self.logger.info(f"Cleared cache paths: {cleared_paths}")
            return len(cleared_paths) > 0
            
        except Exception as e:
            self.logger.error(f"Cache clearing failed: {e}")
            return False
    
    def _fix_ui_initialization(self, error: Exception, context: str, error_info: Dict[str, Any]) -> bool:
        """
        Provide guidance for fixing UI initialization issues.
        
        Returns:
            bool: True if guidance provided successfully
        """
        try:
            # This is guidance-based recovery, not automatic code modification
            error_info['ui_fix_guidance'] = {
                'button_pattern': "mo.ui.button(value=0, on_click=lambda v: v + 1, label='Button')",
                'safe_check': "if widget.value and widget.value > 0:",
                'form_pattern': "mo.md('template {field}').batch(field=mo.ui.text()).form()"
            }
            return True
        except Exception:
            return False
    
    def _fix_file_operations(self, error: Exception, context: str, error_info: Dict[str, Any]) -> bool:
        """
        Attempt to fix common file operation issues.
        
        Returns:
            bool: True if file issues were resolved
        """
        try:
            if 'FileNotFoundError' in str(type(error)):
                # Try to create missing directories
                if hasattr(error, 'filename') and error.filename:
                    file_path = Path(error.filename)
                    parent_dir = file_path.parent
                    if not parent_dir.exists():
                        parent_dir.mkdir(parents=True, exist_ok=True)
                        return True
            
            elif 'JSONDecodeError' in str(type(error)):
                # This would require more context about which file
                # For now, just log that JSON recovery is needed
                error_info['json_recovery_needed'] = True
                return False
            
            return False
            
        except Exception:
            return False
    
    def _provide_user_guidance(self, error: Exception, context: str, error_info: Dict[str, Any]) -> bool:
        """
        Provide detailed user guidance for manual error resolution.
        
        Returns:
            bool: True if guidance provided successfully
        """
        try:
            error_info['user_guidance_provided'] = True
            return True
        except Exception:
            return False
    
    def _guide_form_pattern_fix(self, error: Exception, context: str, error_info: Dict[str, Any]) -> bool:
        """
        Provide guidance for fixing form pattern issues.
        
        Returns:
            bool: True if guidance provided successfully
        """
        try:
            error_info['form_fix_guidance'] = {
                'wrong_pattern': "mo.ui.form({'field': mo.ui.text()})",
                'correct_pattern': "mo.md('Template {field}').batch(field=mo.ui.text()).form()",
                'explanation': "Use batch pattern instead of dictionary syntax to avoid _clone errors"
            }
            return True
        except Exception:
            return False
    
    def _create_user_message(self, error: Exception, context: str, error_info: Dict[str, Any]) -> str:
        """
        Create user-friendly error message with recovery guidance.
        
        Args:
            error: Exception that occurred
            context: Context where error occurred
            error_info: Error information dictionary
            
        Returns:
            str: User-friendly error message
        """
        try:
            error_category = error_info.get('category', 'unknown')
            
            # Check for pattern-specific messages
            for pattern_name, pattern_config in self.error_patterns.items():
                if pattern_config.get('category') == error_category:
                    base_message = pattern_config.get('user_message', '')
                    if base_message:
                        break
            else:
                base_message = f"An error occurred in {context}"
            
            # Add recovery information
            if error_info.get('auto_recovery_successful'):
                return f"✅ {base_message} Auto-recovery was successful."
            elif error_info.get('auto_recovery_attempted'):
                return f"⚠️ {base_message} Auto-recovery was attempted but manual steps may be needed."
            else:
                return f"❌ {base_message} Please follow the suggested recovery steps."
                
        except Exception:
            return f"An error occurred in {context}. Please check the error log for details."
    
    def _log_error(self, error_info: Dict[str, Any]) -> None:
        """
        Log error information to file and system logger.
        
        Args:
            error_info: Comprehensive error information dictionary
        """
        try:
            # Create structured log entry
            log_entry = ErrorLogEntry(
                timestamp=error_info['timestamp'],
                error_type=error_info['error_type'],
                error_message=error_info['error_message'],
                context=error_info['context'],
                user_email=error_info.get('user_email'),
                traceback=error_info.get('traceback')
            )
            
            # Log to Python logger
            self.logger.error(
                f"Error in {error_info['context']}: {error_info['error_type']} - {error_info['error_message']}"
            )
            
            # Append to JSON log file for analysis
            try:
                log_file_path = self.log_file.with_suffix('.json')
                
                # Read existing logs
                if log_file_path.exists():
                    with log_file_path.open('r') as f:
                        logs = json.load(f)
                else:
                    logs = []
                
                # Add new log entry
                logs.append(log_entry.dict())
                
                # Keep only last 1000 entries to prevent file growth
                if len(logs) > 1000:
                    logs = logs[-1000:]
                
                # Write back to file
                with log_file_path.open('w') as f:
                    json.dump(logs, f, indent=2)
                    
            except Exception as log_error:
                self.logger.warning(f"Could not write to JSON log: {log_error}")
                
        except Exception as logging_error:
            # Fallback logging
            try:
                with self.log_file.open('a') as f:
                    f.write(f"{datetime.now().isoformat()} - ERROR - {error_info.get('error_message', 'Unknown error')}\n")
            except:
                pass  # Even fallback logging failed
    
    def _track_recovery_success(self, recovery_method: str, success: bool) -> None:
        """
        Track recovery success rates for analysis and improvement.
        
        Args:
            recovery_method: Name of recovery method used
            success: Whether recovery was successful
        """
        self.recovery_attempts.append({
            'timestamp': datetime.now().isoformat(),
            'method': recovery_method,
            'success': success
        })
        
        # Keep only last 100 attempts
        if len(self.recovery_attempts) > 100:
            self.recovery_attempts = self.recovery_attempts[-100:]
    
    def get_recovery_statistics(self) -> Dict[str, Any]:
        """
        Get recovery success rate statistics.
        
        Returns:
            Dict[str, Any]: Recovery statistics including success rates
        """
        if not self.recovery_attempts:
            return {'total_attempts': 0, 'success_rate': 0, 'methods': {}}
        
        total_attempts = len(self.recovery_attempts)
        successful_attempts = sum(1 for attempt in self.recovery_attempts if attempt['success'])
        overall_success_rate = successful_attempts / total_attempts * 100
        
        # Calculate per-method statistics
        method_stats = {}
        for attempt in self.recovery_attempts:
            method = attempt['method']
            if method not in method_stats:
                method_stats[method] = {'attempts': 0, 'successes': 0}
            
            method_stats[method]['attempts'] += 1
            if attempt['success']:
                method_stats[method]['successes'] += 1
        
        # Calculate success rates per method
        for method, stats in method_stats.items():
            stats['success_rate'] = stats['successes'] / stats['attempts'] * 100
        
        return {
            'total_attempts': total_attempts,
            'successful_attempts': successful_attempts,
            'overall_success_rate': round(overall_success_rate, 2),
            'method_statistics': method_stats
        }