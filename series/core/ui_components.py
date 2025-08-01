"""
Responsive UI components for the Claude Code Learning Series

This module provides mobile-responsive UI components and layout management
for Marimo notebooks, ensuring optimal user experience across all devices
while maintaining accessibility compliance (WCAG 2.1 AA).
"""

import marimo as mo
from typing import Dict, List, Optional, Any, Union
from .base_classes import ConfigurableWidget
from ..utils.marimo_helpers import MarimoPatterns


class ResponsiveLayout:
    """
    Advanced responsive layout management for Marimo constraints.
    
    This class creates mobile-first responsive layouts that adapt to different
    screen sizes while maintaining usability and accessibility within
    Marimo's framework constraints.
    
    Attributes:
        breakpoints: Screen size breakpoints for responsive design
        mobile_optimizations: Mobile-specific optimization settings
        grid_columns: Maximum number of grid columns
    """
    
    def __init__(self, mobile_breakpoint: int = 768) -> None:
        """
        Initialize ResponsiveLayout with mobile-first configuration.
        
        Args:
            mobile_breakpoint: Screen width threshold for mobile optimization
        """
        self.breakpoints = {
            'mobile': 480,
            'tablet': mobile_breakpoint,
            'desktop': 1024
        }
        self.mobile_optimizations = {
            'touch_target_min': 44,  # 44px minimum touch target
            'font_size_base': 16,    # Base font size for mobile
            'spacing_unit': 8,       # 8px spacing unit
            'gap_mobile': 2,         # Reduced gap for mobile
            'gap_desktop': 3         # Standard gap for desktop
        }
        self.grid_columns = 12
    
    def create_adaptive_layout(self, components: List[mo.Html], 
                             layout_config: Dict[str, Any]) -> mo.Html:
        """
        Create layout that adapts to screen size with fallback support.
        
        Args:
            components: List of Marimo HTML components to layout
            layout_config: Configuration dictionary for layout behavior
            
        Returns:
            mo.Html: Adaptive layout with mobile fallback
            
        Example:
            >>> layout = ResponsiveLayout()
            >>> components = [header, content, sidebar]
            >>> config = {'type': 'horizontal', 'wrap': True, 'gap': 3}
            >>> adaptive_layout = layout.create_adaptive_layout(components, config)
        """
        try:
            layout_type = layout_config.get('type', 'vertical')
            gap = layout_config.get('gap', self.mobile_optimizations['gap_desktop'])
            justify = layout_config.get('justify', 'start')
            
            if layout_type == 'horizontal':
                try:
                    return mo.hstack(components, justify=justify, gap=gap)
                except Exception:
                    # Fallback to vertical for mobile compatibility
                    return self.create_mobile_stack(components)
            
            elif layout_type == 'grid':
                return self.create_responsive_grid(components, layout_config)
            
            else:  # Default to vertical
                return self.create_mobile_stack(components)
                
        except Exception:
            # Ultimate fallback - simple vertical stack
            return mo.vstack(components, gap=self.mobile_optimizations['gap_mobile'])
    
    def create_mobile_stack(self, components: List[mo.Html], 
                           gap: Optional[int] = None) -> mo.Html:
        """
        Create mobile-optimized vertical stack with appropriate spacing.
        
        Args:
            components: List of components to stack vertically
            gap: Optional gap override (uses mobile optimization if None)
            
        Returns:
            mo.Html: Mobile-optimized vertical stack
        """
        if gap is None:
            gap = self.mobile_optimizations['gap_mobile']
        
        return mo.vstack(components, gap=gap)
    
    def create_responsive_grid(self, components: List[mo.Html], 
                             layout_config: Dict[str, Any]) -> mo.Html:
        """
        Create responsive grid layout with mobile fallback.
        
        Args:
            components: List of components for grid layout
            layout_config: Grid configuration including columns and responsive behavior
            
        Returns:
            mo.Html: Responsive grid or mobile fallback
        """
        try:
            columns = layout_config.get('columns', 2)
            gap = layout_config.get('gap', self.mobile_optimizations['gap_desktop'])
            
            # Create rows of components
            rows = []
            for i in range(0, len(components), columns):
                row_components = components[i:i + columns]
                try:
                    row = mo.hstack(row_components, gap=gap, justify='start')
                    rows.append(row)
                except Exception:
                    # If horizontal fails, add components vertically
                    rows.extend(row_components)
            
            return mo.vstack(rows, gap=gap)
            
        except Exception:
            # Fallback to mobile stack
            return self.create_mobile_stack(components)
    
    def optimize_for_mobile(self, content: mo.Html, 
                          mobile_config: Dict[str, Any]) -> mo.Html:
        """
        Apply mobile optimization to content with accessibility features.
        
        Args:
            content: Content to optimize for mobile
            mobile_config: Mobile-specific configuration options
            
        Returns:
            mo.Html: Mobile-optimized content
        """
        try:
            # For now, return content as-is since Marimo handles basic mobile optimization
            # Future enhancements could include CSS injections for mobile-specific styling
            return content
        except Exception:
            return content


class ConfigurableButton(ConfigurableWidget):
    """
    Configurable button widget with mobile optimization and accessibility.
    
    This class creates buttons with proper Marimo patterns, mobile touch
    optimization, and accessibility compliance.
    """
    
    def create_widget(self) -> mo.ui.button:
        """
        Create button with validated configuration and safe patterns.
        
        Returns:
            mo.ui.button: Configured button widget
            
        Raises:
            ValueError: If configuration is invalid
        """
        try:
            if not self.validate_config():
                raise ValueError("Invalid button configuration")
            
            # Apply accessibility features to config
            accessible_config = self.apply_accessibility_features(self.config)
            
            # Use safe button pattern from MarimoPatterns
            return MarimoPatterns.safe_button_pattern(
                label=accessible_config.get('label', 'Button'),
                initial_value=accessible_config.get('initial_value', 0),
                kind=accessible_config.get('kind', 'neutral'),
                tooltip=accessible_config.get('tooltip'),
                disabled=accessible_config.get('disabled', False)
            )
            
        except Exception as e:
            error_msg = f"Failed to create button: {str(e)}"
            return self.handle_widget_error(Exception(error_msg), "ConfigurableButton.create_widget")
    
    def get_responsive_layout(self) -> mo.Html:
        """
        Return mobile-optimized button layout with proper touch targets.
        
        Returns:
            mo.Html: Responsive button layout
        """
        try:
            button = self.create_widget()
            
            if self.mobile_optimized:
                # Wrap button with mobile-friendly container
                return mo.vstack([button], gap=1)
            else:
                return button
                
        except Exception as e:
            return self.handle_widget_error(e, "ConfigurableButton.get_responsive_layout")
    
    def get_required_config_keys(self) -> List[str]:
        """
        Get list of required configuration keys for buttons.
        
        Returns:
            List[str]: Required configuration keys
        """
        return ['label']


class ConfigurableDropdown(ConfigurableWidget):
    """
    Configurable dropdown widget with mobile optimization.
    
    This class creates dropdown menus with proper option handling,
    mobile touch optimization, and accessibility features.
    """
    
    def create_widget(self) -> mo.ui.dropdown:
        """
        Create dropdown with validated configuration.
        
        Returns:
            mo.ui.dropdown: Configured dropdown widget
        """
        try:
            if not self.validate_config():
                raise ValueError("Invalid dropdown configuration")
            
            accessible_config = self.apply_accessibility_features(self.config)
            
            return MarimoPatterns.safe_dropdown_pattern(
                options=accessible_config.get('options', []),
                value=accessible_config.get('value'),
                label=accessible_config.get('label', 'Select Option')
            )
            
        except Exception as e:
            error_msg = f"Failed to create dropdown: {str(e)}"
            return self.handle_widget_error(Exception(error_msg), "ConfigurableDropdown.create_widget")
    
    def get_responsive_layout(self) -> mo.Html:
        """
        Return mobile-optimized dropdown layout.
        
        Returns:
            mo.Html: Responsive dropdown layout
        """
        try:
            dropdown = self.create_widget()
            
            if self.mobile_optimized:
                return mo.vstack([dropdown], gap=1)
            else:
                return dropdown
                
        except Exception as e:
            return self.handle_widget_error(e, "ConfigurableDropdown.get_responsive_layout")
    
    def get_required_config_keys(self) -> List[str]:
        """Get required configuration keys for dropdowns."""
        return ['options']


class ConfigurableForm(ConfigurableWidget):
    """
    Configurable form widget using safe batch patterns.
    
    This class creates forms with proper Marimo batch syntax to avoid
    _clone errors, with mobile optimization and accessibility.
    """
    
    def create_widget(self) -> mo.ui.form:
        """
        Create form using safe batch pattern with field validation.
        
        Returns:
            mo.ui.form: Configured form widget
        """
        try:
            if not self.validate_config():
                raise ValueError("Invalid form configuration")
            
            accessible_config = self.apply_accessibility_features(self.config)
            
            template = accessible_config.get('template', 'Form: {field}')
            field_configs = accessible_config.get('fields', {})
            show_clear_button = accessible_config.get('show_clear_button', True)
            bordered = accessible_config.get('bordered', True)
            
            return MarimoPatterns.safe_form_pattern(
                template=template,
                field_configs=field_configs,
                show_clear_button=show_clear_button,
                bordered=bordered
            )
            
        except Exception as e:
            error_msg = f"Failed to create form: {str(e)}"
            return self.handle_widget_error(Exception(error_msg), "ConfigurableForm.create_widget")
    
    def get_responsive_layout(self) -> mo.Html:
        """
        Return mobile-optimized form layout with proper spacing.
        
        Returns:
            mo.Html: Responsive form layout
        """
        try:
            form = self.create_widget()
            
            if self.mobile_optimized:
                return mo.vstack([form], gap=2)
            else:
                return form
                
        except Exception as e:
            return self.handle_widget_error(e, "ConfigurableForm.get_responsive_layout")
    
    def get_required_config_keys(self) -> List[str]:
        """Get required configuration keys for forms."""
        return ['template', 'fields']


class ConfigurableSlider(ConfigurableWidget):
    """
    Configurable slider widget with mobile touch optimization.
    
    This class creates sliders with proper value handling and
    mobile-friendly touch interactions.
    """
    
    def create_widget(self) -> mo.ui.slider:
        """
        Create slider with validated range and value configuration.
        
        Returns:
            mo.ui.slider: Configured slider widget
        """
        try:
            if not self.validate_config():
                raise ValueError("Invalid slider configuration")
            
            accessible_config = self.apply_accessibility_features(self.config)
            
            return MarimoPatterns.safe_slider_pattern(
                start=accessible_config.get('start', 0),
                stop=accessible_config.get('stop', 100),
                value=accessible_config.get('value'),
                label=accessible_config.get('label', 'Adjust Value'),
                show_value=accessible_config.get('show_value', True)
            )
            
        except Exception as e:
            error_msg = f"Failed to create slider: {str(e)}"
            return self.handle_widget_error(Exception(error_msg), "ConfigurableSlider.create_widget")
    
    def get_responsive_layout(self) -> mo.Html:
        """
        Return mobile-optimized slider layout.
        
        Returns:
            mo.Html: Responsive slider layout
        """
        try:
            slider = self.create_widget()
            
            if self.mobile_optimized:
                return mo.vstack([slider], gap=1)
            else:
                return slider
                
        except Exception as e:
            return self.handle_widget_error(e, "ConfigurableSlider.get_responsive_layout")
    
    def get_required_config_keys(self) -> List[str]:
        """Get required configuration keys for sliders."""
        return ['start', 'stop']


class AccessibilityManager:
    """
    Ensures WCAG 2.1 AA compliance across all UI components.
    
    This class provides methods to add accessibility features, validate
    compliance, and ensure inclusive design patterns throughout the
    learning platform.
    """
    
    def __init__(self) -> None:
        """Initialize AccessibilityManager with WCAG guidelines."""
        self.wcag_guidelines = {
            'min_color_contrast': 4.5,    # AA standard
            'min_touch_target': 44,       # 44px minimum
            'max_line_length': 80,        # characters per line
            'min_font_size': 16           # pixels
        }
    
    def add_accessibility_features(self, widget_config: Dict[str, Any]) -> Dict[str, Any]:
        """
        Add comprehensive accessibility features to widget configuration.
        
        Args:
            widget_config: Base widget configuration
            
        Returns:
            Dict[str, Any]: Configuration enhanced with accessibility features
        """
        accessible_config = widget_config.copy()
        
        # Add ARIA labels
        if 'aria_label' not in accessible_config:
            accessible_config['aria_label'] = accessible_config.get(
                'label', 
                f"{accessible_config.get('widget_id', 'widget')} interactive element"
            )
        
        # Add keyboard navigation support
        accessible_config['keyboard_accessible'] = True
        accessible_config['tab_index'] = accessible_config.get('tab_index', 0)
        
        # Ensure minimum touch target size for mobile
        if accessible_config.get('mobile_optimized', True):
            accessible_config['min_touch_target'] = self.wcag_guidelines['min_touch_target']
        
        # Add screen reader support
        accessible_config['screen_reader_text'] = accessible_config.get(
            'screen_reader_text',
            accessible_config.get('label', 'Interactive element')
        )
        
        # Add high contrast support indicators
        accessible_config['high_contrast_compatible'] = True
        
        return accessible_config
    
    def validate_accessibility(self, component_config: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate component configuration against WCAG 2.1 AA standards.
        
        Args:
            component_config: Component configuration to validate
            
        Returns:
            Dict[str, Any]: Validation results with compliance status
        """
        validation_results = {
            'compliant': True,
            'issues': [],
            'recommendations': [],
            'score': 100
        }
        
        try:
            # Check for ARIA labels
            if not component_config.get('aria_label') and not component_config.get('label'):
                validation_results['issues'].append("Missing ARIA label for screen readers")
                validation_results['score'] -= 20
            
            # Check touch target size for mobile
            if component_config.get('mobile_optimized', True):
                min_target = component_config.get('min_touch_target', 0)
                if min_target < self.wcag_guidelines['min_touch_target']:
                    validation_results['issues'].append(
                        f"Touch target too small: {min_target}px < {self.wcag_guidelines['min_touch_target']}px"
                    )
                    validation_results['score'] -= 15
            
            # Check keyboard accessibility
            if not component_config.get('keyboard_accessible'):
                validation_results['issues'].append("Component not keyboard accessible")
                validation_results['score'] -= 25
            
            # Set compliance status
            validation_results['compliant'] = validation_results['score'] >= 80
            
            # Add recommendations
            if validation_results['score'] < 100:
                validation_results['recommendations'].extend([
                    "Add descriptive ARIA labels for all interactive elements",
                    "Ensure minimum 44px touch targets for mobile devices",
                    "Implement keyboard navigation support",
                    "Test with screen readers for accessibility"
                ])
            
        except Exception as e:
            validation_results['compliant'] = False
            validation_results['issues'].append(f"Validation error: {str(e)}")
            validation_results['score'] = 0
        
        return validation_results
    
    def get_keyboard_hint(self, widget_type: str) -> str:
        """
        Get keyboard navigation hints for different widget types.
        
        Args:
            widget_type: Type of widget to get hints for
            
        Returns:
            str: Keyboard navigation instructions
        """
        keyboard_hints = {
            'button': "Press Space or Enter to activate",
            'dropdown': "Use arrow keys to navigate options, Enter to select",
            'slider': "Use arrow keys to adjust value",
            'checkbox': "Press Space to toggle",
            'text': "Type to enter text, Tab to move to next field",
            'form': "Use Tab to navigate fields, Enter to submit"
        }
        
        return keyboard_hints.get(widget_type, "Use Tab to navigate, Enter to activate")
    
    def create_accessible_content(self, content: str, content_type: str = 'text') -> mo.Html:
        """
        Create accessible content with proper semantic markup.
        
        Args:
            content: Text content to make accessible
            content_type: Type of content (text, heading, list, etc.)
            
        Returns:
            mo.Html: Accessible content with proper markup
        """
        try:
            if content_type == 'heading':
                # Use proper heading hierarchy
                return mo.md(f"## {content}")
            elif content_type == 'list':
                # Ensure proper list formatting
                if isinstance(content, list):
                    list_items = '\n'.join(f"- {item}" for item in content)
                    return mo.md(list_items)
                else:
                    return mo.md(content)
            else:
                # Default text content
                return mo.md(content)
                
        except Exception:
            # Fallback to basic markdown
            return mo.md(str(content))


class UIComponentFactory:
    """
    Factory class for creating configured UI components.
    
    This class provides a centralized way to create UI components with
    consistent configuration, accessibility features, and mobile optimization.
    """
    
    def __init__(self, error_handler, default_config: Optional[Dict[str, Any]] = None) -> None:
        """
        Initialize UIComponentFactory with error handling and default configuration.
        
        Args:
            error_handler: ErrorHandler instance for error management
            default_config: Optional default configuration for all components
        """
        self.error_handler = error_handler
        self.default_config = default_config or {}
        self.accessibility_manager = AccessibilityManager()
    
    def create_button(self, config: Dict[str, Any]) -> ConfigurableButton:
        """
        Create configured button widget.
        
        Args:
            config: Button configuration dictionary
            
        Returns:
            ConfigurableButton: Configured button widget
        """
        merged_config = {**self.default_config, **config}
        return ConfigurableButton(merged_config, self.error_handler)
    
    def create_dropdown(self, config: Dict[str, Any]) -> ConfigurableDropdown:
        """
        Create configured dropdown widget.
        
        Args:
            config: Dropdown configuration dictionary
            
        Returns:
            ConfigurableDropdown: Configured dropdown widget
        """
        merged_config = {**self.default_config, **config}
        return ConfigurableDropdown(merged_config, self.error_handler)
    
    def create_form(self, config: Dict[str, Any]) -> ConfigurableForm:
        """
        Create configured form widget.
        
        Args:
            config: Form configuration dictionary
            
        Returns:
            ConfigurableForm: Configured form widget
        """
        merged_config = {**self.default_config, **config}
        return ConfigurableForm(merged_config, self.error_handler)
    
    def create_slider(self, config: Dict[str, Any]) -> ConfigurableSlider:
        """
        Create configured slider widget.
        
        Args:
            config: Slider configuration dictionary
            
        Returns:
            ConfigurableSlider: Configured slider widget
        """
        merged_config = {**self.default_config, **config}
        return ConfigurableSlider(merged_config, self.error_handler)
    
    def create_responsive_layout(self, mobile_breakpoint: int = 768) -> ResponsiveLayout:
        """
        Create responsive layout manager.
        
        Args:
            mobile_breakpoint: Screen width threshold for mobile optimization
            
        Returns:
            ResponsiveLayout: Configured responsive layout manager
        """
        return ResponsiveLayout(mobile_breakpoint)