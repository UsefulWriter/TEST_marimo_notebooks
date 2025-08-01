"""
Abstract base classes for the Claude Code Learning Series

This module defines the foundational abstract classes that all learning modules
and UI components must inherit from, ensuring consistent interfaces and behavior
across the entire learning platform.
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Any, TYPE_CHECKING
import marimo as mo

if TYPE_CHECKING:
    from .user_management import UserManager
    from .error_handler import ErrorHandler


class BaseModule(ABC):
    """
    Abstract base class for all learning modules.
    
    This class defines the core interface that all learning modules must implement,
    ensuring consistent behavior, progress tracking, and error handling across
    the entire learning platform.
    
    Attributes:
        user_manager: UserManager instance for user authentication and data persistence
        error_handler: ErrorHandler instance for comprehensive error management
        module_id: Unique identifier for this module
        title: Human-readable title for this module
        objectives: List of learning objectives for this module
    """
    
    def __init__(self, user_manager: 'UserManager', error_handler: 'ErrorHandler') -> None:
        """
        Initialize the base module with required dependencies.
        
        Args:
            user_manager: UserManager instance for user operations
            error_handler: ErrorHandler instance for error management
        """
        self.user_manager = user_manager
        self.error_handler = error_handler
        self.module_id: str = ""
        self.title: str = ""
        self.objectives: List[str] = []
        self.description: str = ""
        self.estimated_time_minutes: int = 0
        
    @abstractmethod
    def render_content(self) -> mo.Html:
        """
        Render the main module content with proper Marimo patterns.
        
        This method must be implemented by each concrete module to provide
        the interactive learning content. Must follow proven Marimo UI patterns
        to avoid variable dependency issues and cache conflicts.
        
        Returns:
            mo.Html: Rendered module content using safe Marimo patterns
            
        Raises:
            NotImplementedError: If not implemented by concrete class
        """
        pass
        
    @abstractmethod
    def get_progress_data(self) -> Dict[str, Any]:
        """
        Get current progress data for JSON persistence.
        
        This method must return a dictionary containing all progress information
        that needs to be persisted between user sessions. The data should be
        JSON-serializable and include completion status, activity tracking,
        and any module-specific progress indicators.
        
        Returns:
            Dict[str, Any]: JSON-serializable progress data
            
        Raises:
            NotImplementedError: If not implemented by concrete class
        """
        pass
        
    @abstractmethod
    def load_progress_data(self, data: Dict[str, Any]) -> None:
        """
        Load progress data from JSON persistence.
        
        This method must restore the module state from previously saved
        progress data. Should handle missing or corrupted data gracefully
        and provide sensible defaults.
        
        Args:
            data: Previously saved progress data from get_progress_data()
            
        Raises:
            NotImplementedError: If not implemented by concrete class
        """
        pass
        
    @abstractmethod
    def validate_completion(self) -> bool:
        """
        Check if module requirements are met for completion.
        
        This method should evaluate whether the user has completed all
        required activities and learning objectives for this module.
        Used for progress tracking and unlocking subsequent modules.
        
        Returns:
            bool: True if module is complete, False otherwise
            
        Raises:
            NotImplementedError: If not implemented by concrete class
        """
        pass
        
    def get_module_info(self) -> Dict[str, Any]:
        """
        Get module metadata information.
        
        Returns basic information about this module including ID, title,
        objectives, and estimated completion time.
        
        Returns:
            Dict[str, Any]: Module metadata
        """
        return {
            'module_id': self.module_id,
            'title': self.title,
            'description': self.description,
            'objectives': self.objectives,
            'estimated_time_minutes': self.estimated_time_minutes
        }
        
    def handle_module_error(self, error: Exception, context: str) -> mo.Html:
        """
        Handle errors within module context with user-friendly feedback.
        
        Provides a consistent way for modules to handle errors by delegating
        to the error handler and returning appropriate user feedback.
        
        Args:
            error: The exception that occurred
            context: Context description for error logging
            
        Returns:
            mo.Html: User-friendly error message with recovery guidance
        """
        try:
            error_info = self.error_handler.handle_error(error, context)
            return mo.md(f"❌ **Error in {self.title}:** {error_info['user_message']}")
        except Exception as e:
            # Fallback error handling if error handler fails
            return mo.md(f"❌ **System Error:** An unexpected error occurred in {self.title}. Please try refreshing the page.")


class ConfigurableWidget(ABC):
    """
    Abstract base class for all UI widgets with JSON configuration support.
    
    This class provides a foundation for creating UI components that can be
    easily configured through JSON files, supporting mobile responsiveness
    and accessibility compliance.
    
    Attributes:
        config: Configuration dictionary for this widget
        error_handler: ErrorHandler instance for error management
        mobile_optimized: Whether this widget is optimized for mobile devices
        accessible: Whether this widget meets accessibility standards
    """
    
    def __init__(self, config: Dict[str, Any], error_handler: 'ErrorHandler') -> None:
        """
        Initialize the configurable widget with configuration and error handling.
        
        Args:
            config: Configuration dictionary containing widget settings
            error_handler: ErrorHandler instance for error management
        """
        self.config = config
        self.error_handler = error_handler
        self.mobile_optimized = config.get('mobile_optimized', True)
        self.accessible = config.get('accessible', True)
        self.widget_id = config.get('widget_id', 'default_widget')
        self.css_classes = config.get('css_classes', [])
        
    @abstractmethod
    def create_widget(self) -> mo.ui:
        """
        Create the widget based on configuration.
        
        This method must be implemented by each concrete widget class to
        create the actual Marimo UI component based on the provided configuration.
        Must follow proven Marimo patterns to avoid common issues.
        
        Returns:
            mo.ui: The created Marimo UI widget
            
        Raises:
            NotImplementedError: If not implemented by concrete class
        """
        pass
        
    @abstractmethod
    def get_responsive_layout(self) -> mo.Html:
        """
        Return mobile-responsive layout for this widget.
        
        This method must provide a mobile-optimized layout that adapts
        to different screen sizes while maintaining usability and accessibility.
        
        Returns:
            mo.Html: Mobile-responsive widget layout
            
        Raises:
            NotImplementedError: If not implemented by concrete class
        """
        pass
        
    def validate_config(self) -> bool:
        """
        Validate the widget configuration.
        
        Checks that all required configuration keys are present and have
        valid values. Provides warnings for missing optional configurations.
        
        Returns:
            bool: True if configuration is valid, False otherwise
        """
        try:
            required_keys = self.get_required_config_keys()
            for key in required_keys:
                if key not in self.config:
                    self.error_handler.handle_error(
                        ValueError(f"Missing required configuration key: {key}"),
                        f"ConfigurableWidget.validate_config for {self.widget_id}"
                    )
                    return False
            return True
        except Exception as e:
            self.error_handler.handle_error(e, f"ConfigurableWidget.validate_config for {self.widget_id}")
            return False
            
    def get_required_config_keys(self) -> List[str]:
        """
        Get list of required configuration keys for this widget type.
        
        Override this method in concrete classes to specify which configuration
        keys are required for proper widget functioning.
        
        Returns:
            List[str]: List of required configuration key names
        """
        return []
        
    def apply_accessibility_features(self, widget_config: Dict[str, Any]) -> Dict[str, Any]:
        """
        Apply accessibility features to widget configuration.
        
        Adds ARIA labels, keyboard navigation support, and other accessibility
        features to ensure WCAG 2.1 AA compliance.
        
        Args:
            widget_config: Base widget configuration
            
        Returns:
            Dict[str, Any]: Configuration with accessibility features added
        """
        if self.accessible:
            accessible_config = widget_config.copy()
            
            # Add ARIA label if not present
            if 'aria_label' not in accessible_config:
                accessible_config['aria_label'] = accessible_config.get('label', f'{self.widget_id} widget')
                
            # Add keyboard navigation hint
            accessible_config['keyboard_accessible'] = True
            
            # Ensure minimum touch target size for mobile
            if self.mobile_optimized:
                accessible_config['min_touch_target'] = 44  # 44px minimum
                
            return accessible_config
        
        return widget_config
        
    def handle_widget_error(self, error: Exception, context: str) -> mo.Html:
        """
        Handle widget-specific errors with user feedback.
        
        Provides consistent error handling for widget creation and interaction
        errors, with appropriate user guidance.
        
        Args:
            error: The exception that occurred
            context: Context description for error logging
            
        Returns:
            mo.Html: User-friendly error message
        """
        try:
            error_info = self.error_handler.handle_error(error, context)
            return mo.md(f"⚠️ **Widget Error:** {error_info['user_message']}")
        except Exception as e:
            # Fallback error handling
            return mo.md(f"⚠️ **Widget Error:** Unable to create {self.widget_id}. Please check configuration.")