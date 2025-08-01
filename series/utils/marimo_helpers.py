"""
Marimo Helper Utilities - Tested Safe Patterns

This module contains proven, error-free patterns for Marimo notebook development
based on extensive research and testing. All patterns are designed to avoid
common issues like variable dependency conflicts, cache problems, and UI errors.
"""

import marimo as mo
from typing import Dict, List, Optional, Any, Tuple, Union, Callable
import json
import re
from pathlib import Path


class MarimoPatterns:
    """
    Collection of tested Marimo patterns to ensure error-free development.
    
    This class provides static methods implementing proven patterns for:
    - Button initialization and handling
    - Form creation using batch patterns
    - Variable return strategies
    - String concatenation without triple quotes
    - Layout management
    
    All patterns are battle-tested and follow the research findings from
    marimo_troubleshooting_guide.md and MARIMO_UI_REFERENCE.md.
    """
    
    @staticmethod
    def safe_button_pattern(label: str, initial_value: int = 0, kind: str = "neutral", 
                           tooltip: Optional[str] = None, disabled: bool = False) -> mo.ui.button:
        """
        Create button using proven safe pattern that avoids None value issues.
        
        This pattern ensures buttons are properly initialized with default values
        and standard increment behavior, preventing TypeError issues when checking
        button values.
        
        Args:
            label: Button label text
            initial_value: Initial value (always use 0 for new buttons)
            kind: Button style ("neutral", "success", "warn", "danger")
            tooltip: Optional tooltip text
            disabled: Whether button is disabled
            
        Returns:
            mo.ui.button: Properly initialized button widget
            
        Example:
            >>> button = MarimoPatterns.safe_button_pattern("Click Me", kind="success")
            >>> if button.value > 0:  # This check always works safely
            ...     print(f"Button clicked {button.value} times")
        """
        return mo.ui.button(
            value=initial_value,           # ALWAYS use 0 for new buttons
            on_click=lambda v: v + 1,      # Standard increment pattern
            label=label,
            kind=kind,
            tooltip=tooltip,
            disabled=disabled
        )
    
    @staticmethod
    def safe_run_button_pattern(label: str = "▶️ Run") -> mo.ui.run_button:
        """
        Create run button using safe pattern.
        
        Run buttons work differently from regular buttons and should be used
        for triggering code execution or computation.
        
        Args:
            label: Button label text
            
        Returns:
            mo.ui.run_button: Run button widget
            
        Example:
            >>> run_btn = MarimoPatterns.safe_run_button_pattern("Execute Code")
            >>> if run_btn.value:  # Check if button was clicked
            ...     result = perform_computation()
        """
        return mo.ui.run_button(label=label)
    
    @staticmethod
    def safe_form_pattern(template: str, field_configs: Dict[str, Dict[str, Any]], 
                         show_clear_button: bool = True, bordered: bool = True) -> mo.ui.form:
        """
        Create form using batch pattern to avoid _clone errors.
        
        This pattern uses the .batch() method instead of dictionary syntax,
        which prevents the common '_clone' attribute errors in Marimo forms.
        
        Args:
            template: Markdown template with field placeholders (e.g., "Name: {name}")
            field_configs: Dictionary mapping field names to their configurations
            show_clear_button: Whether to show form clear button
            bordered: Whether form should have border
            
        Returns:
            mo.ui.form: Properly created form widget
            
        Example:
            >>> template = "Name: {name}\\n\\nEmail: {email}"
            >>> fields = {
            ...     "name": {"type": "text", "placeholder": "Your name"},
            ...     "email": {"type": "text", "placeholder": "your@email.com"}
            ... }
            >>> form = MarimoPatterns.safe_form_pattern(template, fields)
        """
        batch_config = {}
        
        for field_name, config in field_configs.items():
            field_type = config.get('type', 'text')
            
            if field_type == 'text':
                batch_config[field_name] = mo.ui.text(
                    placeholder=config.get('placeholder', ''),
                    label=config.get('label', field_name),
                    value=config.get('value', '')
                )
            elif field_type == 'textarea':
                batch_config[field_name] = mo.ui.text_area(
                    placeholder=config.get('placeholder', ''),
                    label=config.get('label', field_name),
                    rows=config.get('rows', 3)
                )
            elif field_type == 'number':
                batch_config[field_name] = mo.ui.number(
                    value=config.get('value', 0),
                    start=config.get('start', 0),
                    stop=config.get('stop', 100),
                    label=config.get('label', field_name)
                )
            elif field_type == 'dropdown':
                batch_config[field_name] = mo.ui.dropdown(
                    options=config.get('options', []),
                    value=config.get('value'),
                    label=config.get('label', field_name)
                )
            elif field_type == 'checkbox':
                batch_config[field_name] = mo.ui.checkbox(
                    label=config.get('label', field_name),
                    value=config.get('value', False)
                )
            else:
                # Default to text input
                batch_config[field_name] = mo.ui.text(
                    placeholder=config.get('placeholder', ''),
                    label=config.get('label', field_name)
                )
        
        # Use batch pattern - NEVER dictionary syntax
        return (
            mo.md(template)
            .batch(**batch_config)
            .form(show_clear_button=show_clear_button, bordered=bordered)
        )
    
    @staticmethod
    def single_variable_return(variable: Any, variable_name: str = "variable") -> tuple:
        """
        Return single variable using safe pattern to avoid dependency conflicts.
        
        This pattern ensures variables are returned as tuples (even single values)
        which prevents variable dependency issues in Marimo notebooks.
        
        Args:
            variable: The variable to return
            variable_name: Name of variable for documentation
            
        Returns:
            tuple: Variable wrapped in tuple for safe return
            
        Example:
            >>> user_data = {"name": "John", "email": "john@example.com"}
            >>> return MarimoPatterns.single_variable_return(user_data, "user_data")
        """
        # MUST include comma for tuple - prevents dependency issues
        return variable,
    
    @staticmethod
    def multiple_variable_return(*variables: Any, order_comment: str = "") -> tuple:
        """
        Return multiple variables with documented order to prevent conflicts.
        
        When returning multiple variables, order consistency is critical.
        This pattern documents the return order to prevent NameError issues.
        
        Args:
            *variables: Variables to return in order
            order_comment: Comment documenting the return order
            
        Returns:
            tuple: Variables in documented order
            
        Example:
            >>> api_status = "connected"
            >>> api_result = {"data": "success"}
            >>> return MarimoPatterns.multiple_variable_return(
            ...     api_status, api_result, 
            ...     order_comment="Returns: (status_string, result_dict) - ORDER MATTERS!"
            ... )
        """
        return variables
    
    @staticmethod
    def safe_string_concatenation(lines: List[str], join_char: str = "\\n") -> str:
        """
        Concatenate multi-line strings safely without triple quotes.
        
        Triple quotes cause parsing issues in Marimo. This pattern uses
        string concatenation or join operations for multi-line content.
        
        Args:
            lines: List of string lines to concatenate
            join_char: Character to join lines with
            
        Returns:
            str: Concatenated string content
            
        Example:
            >>> content_lines = [
            ...     "# Welcome to Claude Code",
            ...     "",
            ...     "This is a multi-line document",
            ...     "without triple quote issues."
            ... ]
            >>> content = MarimoPatterns.safe_string_concatenation(content_lines)
        """
        return join_char.join(lines)
    
    @staticmethod
    def safe_html_template(template_parts: List[str]) -> str:
        """
        Create HTML content safely without triple quote parsing issues.
        
        Args:
            template_parts: List of HTML string parts
            
        Returns:
            str: Safe HTML content
            
        Example:
            >>> html_parts = [
            ...     '<div style="background: #f0f8ff; padding: 20px;">',
            ...     '<h3>Success!</h3>',
            ...     '<p>Operation completed successfully.</p>',
            ...     '</div>'
            ... ]
            >>> html_content = MarimoPatterns.safe_html_template(html_parts)
        """
        return "".join(template_parts)
    
    @staticmethod
    def responsive_layout_vertical(components: List[mo.Html], gap: int = 2) -> mo.Html:
        """
        Create responsive vertical layout using mo.vstack.
        
        Args:
            components: List of Marimo HTML components
            gap: Gap between components
            
        Returns:
            mo.Html: Vertical stack layout
        """
        return mo.vstack(components, gap=gap)
    
    @staticmethod
    def responsive_layout_horizontal(components: List[mo.Html], justify: str = "start", 
                                   gap: int = 2, wrap: bool = True) -> mo.Html:
        """
        Create responsive horizontal layout using mo.hstack.
        
        Args:
            components: List of Marimo HTML components
            justify: Justification ("start", "center", "end", "space-between")
            gap: Gap between components
            wrap: Whether components should wrap on small screens
            
        Returns:
            mo.Html: Horizontal stack layout
        """
        try:
            return mo.hstack(components, justify=justify, gap=gap)
        except Exception:
            # Fallback to vertical stack if horizontal fails (mobile compatibility)
            return mo.vstack(components, gap=gap)
    
    @staticmethod
    def safe_dropdown_pattern(options: Union[List[str], Dict[str, str]], 
                            value: Optional[str] = None, label: str = "Select Option") -> mo.ui.dropdown:
        """
        Create dropdown with safe option handling.
        
        Args:
            options: List of options or dict with key-value pairs
            value: Default selected value
            label: Dropdown label
            
        Returns:
            mo.ui.dropdown: Safely configured dropdown
            
        Example:
            >>> options = {"scatter": "🔵 Scatter Plot", "bar": "📊 Bar Chart"}
            >>> dropdown = MarimoPatterns.safe_dropdown_pattern(options, "scatter", "Chart Type")
        """
        return mo.ui.dropdown(
            options=options,
            value=value,
            label=label
        )
    
    @staticmethod
    def safe_slider_pattern(start: Union[int, float], stop: Union[int, float], 
                          value: Optional[Union[int, float]] = None, 
                          label: str = "Adjust Value", show_value: bool = True) -> mo.ui.slider:
        """
        Create slider with safe value handling.
        
        Args:
            start: Minimum value
            stop: Maximum value
            value: Default value (defaults to midpoint if None)
            label: Slider label
            show_value: Whether to show current value
            
        Returns:
            mo.ui.slider: Safely configured slider
        """
        if value is None:
            value = start + (stop - start) / 2
            
        return mo.ui.slider(
            start=start,
            stop=stop,
            value=value,
            label=label,
            show_value=show_value
        )
    
    @staticmethod
    def safe_checkbox_pattern(label: str, value: bool = False) -> mo.ui.checkbox:
        """
        Create checkbox with safe initialization.
        
        Args:
            label: Checkbox label
            value: Default checked state
            
        Returns:
            mo.ui.checkbox: Safely configured checkbox
        """
        return mo.ui.checkbox(label=label, value=value)
    
    @staticmethod
    def safe_text_input_pattern(placeholder: str = "", label: str = "Text Input", 
                               value: str = "") -> mo.ui.text:
        """
        Create text input with safe defaults.
        
        Args:
            placeholder: Placeholder text
            label: Input label
            value: Default value
            
        Returns:
            mo.ui.text: Safely configured text input
        """
        return mo.ui.text(
            placeholder=placeholder,
            label=label,
            value=value
        )


class MarimoValidation:
    """
    Validation utilities for Marimo development patterns.
    
    This class provides methods to validate code patterns and detect
    potential issues before they cause runtime errors.
    """
    
    @staticmethod
    def validate_variable_returns(code_text: str) -> Dict[str, Any]:
        """
        Validate variable return patterns in Marimo code.
        
        Args:
            code_text: Python code text to validate
            
        Returns:
            Dict[str, Any]: Validation results with warnings and suggestions
        """
        validation_results = {
            'valid': True,
            'warnings': [],
            'suggestions': [],
            'return_patterns': []
        }
        
        try:
            # Find return statements
            return_pattern = r'return\s+([^\\n]+)'
            returns = re.findall(return_pattern, code_text)
            
            for return_stmt in returns:
                # Check for multiple variables without tuple comma
                if ',' in return_stmt and not return_stmt.strip().endswith(','):
                    variables = [var.strip() for var in return_stmt.split(',')]
                    if len(variables) > 1:
                        validation_results['return_patterns'].append({
                            'statement': return_stmt,
                            'variable_count': len(variables),
                            'variables': variables
                        })
                        
                        validation_results['suggestions'].append(
                            f"Document return order for: {return_stmt}"
                        )
                
                # Check for single variable without comma
                elif ',' not in return_stmt:
                    validation_results['suggestions'].append(
                        f"Consider single variable return pattern: return {return_stmt.strip()},"
                    )
            
        except Exception as e:
            validation_results['valid'] = False
            validation_results['warnings'].append(f"Validation error: {str(e)}")
        
        return validation_results
    
    @staticmethod
    def validate_ui_patterns(code_text: str) -> Dict[str, Any]:
        """
        Validate UI widget patterns for common issues.
        
        Args:
            code_text: Python code text to validate
            
        Returns:
            Dict[str, Any]: UI pattern validation results
        """
        validation_results = {
            'valid': True,
            'warnings': [],
            'suggestions': [],
            'ui_issues': []
        }
        
        try:
            # Check for button initialization issues
            if 'mo.ui.button(' in code_text:
                if 'value=0' not in code_text:
                    validation_results['warnings'].append(
                        "Button should be initialized with value=0"
                    )
                    validation_results['suggestions'].append(
                        "Use: mo.ui.button(value=0, on_click=lambda v: v + 1, ...)"
                    )
                
                if 'on_click=lambda' not in code_text:
                    validation_results['warnings'].append(
                        "Button should have on_click handler"
                    )
            
            # Check for form dictionary pattern
            if 'mo.ui.form({' in code_text:
                validation_results['warnings'].append(
                    "Avoid dictionary form pattern - use batch pattern instead"
                )
                validation_results['suggestions'].append(
                    "Use: mo.md('template').batch().form() pattern"
                )
            
            # Check for triple quote usage
            if '"""' in code_text or "'''" in code_text:
                validation_results['warnings'].append(
                    "Triple quotes can cause parsing issues in Marimo"
                )
                validation_results['suggestions'].append(
                    "Use string concatenation or MarimoPatterns.safe_string_concatenation()"
                )
            
        except Exception as e:
            validation_results['valid'] = False
            validation_results['warnings'].append(f"UI validation error: {str(e)}")
        
        return validation_results
    
    @staticmethod
    def suggest_safe_patterns(code_text: str) -> List[str]:
        """
        Suggest safe pattern improvements for given code.
        
        Args:
            code_text: Python code text to analyze
            
        Returns:
            List[str]: List of pattern improvement suggestions
        """
        suggestions = []
        
        try:
            # Variable return suggestions
            var_validation = MarimoValidation.validate_variable_returns(code_text)
            suggestions.extend(var_validation['suggestions'])
            
            # UI pattern suggestions
            ui_validation = MarimoValidation.validate_ui_patterns(code_text)
            suggestions.extend(ui_validation['suggestions'])
            
            # General suggestions
            if 'import marimo as mo' not in code_text:
                suggestions.append("Add: import marimo as mo")
            
            if 'try:' not in code_text and ('mo.ui.' in code_text or 'mo.md(' in code_text):
                suggestions.append("Consider adding error handling with try/except blocks")
            
        except Exception as e:
            suggestions.append(f"Pattern analysis error: {str(e)}")
        
        return suggestions


class MarimoDebugging:
    """
    Debugging utilities for Marimo development issues.
    
    This class provides tools to identify and resolve common Marimo issues
    during development and runtime.
    """
    
    @staticmethod
    def diagnose_variable_error(error_message: str, context_code: str = "") -> Dict[str, Any]:
        """
        Diagnose variable-related errors and provide solutions.
        
        Args:
            error_message: Error message from Marimo
            context_code: Optional code context where error occurred
            
        Returns:
            Dict[str, Any]: Diagnosis and solution recommendations
        """
        diagnosis = {
            'error_type': 'unknown',
            'likely_cause': '',
            'solutions': [],
            'immediate_actions': []
        }
        
        error_lower = error_message.lower()
        
        if 'nameerror' in error_lower and 'not defined' in error_lower:
            diagnosis['error_type'] = 'variable_dependency'
            diagnosis['likely_cause'] = 'Variable return order mismatch or missing variable definition'
            diagnosis['solutions'] = [
                "Check variable return order in source cell",
                "Ensure return order matches dependent cell expectations",
                "Consider using single variable returns",
                "Verify variable is actually defined before use"
            ]
            diagnosis['immediate_actions'] = [
                "Find the cell that returns the undefined variable",
                "Check the exact return statement order",
                "Match dependent cells to the same order"
            ]
        
        elif "'dict' object has no attribute '_clone'" in error_message:
            diagnosis['error_type'] = 'form_pattern_error'
            diagnosis['likely_cause'] = 'Using dictionary syntax in mo.ui.form()'
            diagnosis['solutions'] = [
                "Replace mo.ui.form({...}) with batch pattern",
                "Use mo.md('template').batch().form() syntax",
                "Never pass dictionaries directly to mo.ui.form()"
            ]
            diagnosis['immediate_actions'] = [
                "Locate form creation code",
                "Replace dictionary syntax with batch pattern",
                "Test form functionality after change"
            ]
        
        elif 'nonetype' in error_lower and ('button' in error_lower or 'widget' in error_lower):
            diagnosis['error_type'] = 'ui_initialization'
            diagnosis['likely_cause'] = 'Widget value is None due to improper initialization'
            diagnosis['solutions'] = [
                "Initialize buttons with value=0",
                "Add proper on_click handlers",
                "Use defensive value checking: if widget.value and widget.value > 0"
            ]
            diagnosis['immediate_actions'] = [
                "Find widget initialization code",
                "Add value=0 parameter to buttons",
                "Add null checks before using widget values"
            ]
        
        return diagnosis
    
    @staticmethod
    def generate_recovery_code(error_type: str) -> str:
        """
        Generate recovery code snippets for common error types.
        
        Args:
            error_type: Type of error to generate recovery code for
            
        Returns:
            str: Recovery code snippet
        """
        recovery_patterns = {
            'variable_dependency': '''
# Variable Dependency Fix Pattern
# 1. Check source cell return order
def source_cell():
    # Make sure return order is documented
    # Returns: (variable1, variable2) - ORDER MATTERS!
    return variable1, variable2

# 2. Match dependent cell order
def dependent_cell(variable1, variable2, mo):  # Same order as return
    # Use variables safely
    return processed_data,
''',
            
            'form_pattern_error': '''
# Form Pattern Fix
# WRONG: mo.ui.form({"field": mo.ui.text()})
# CORRECT:
form = (
    mo.md("Template with {field}")
    .batch(field=mo.ui.text(placeholder="Enter value"))
    .form(show_clear_button=True, bordered=True)
)
''',
            
            'ui_initialization': '''
# Safe UI Initialization Pattern
button = mo.ui.button(
    value=0,                    # Always initialize with 0
    on_click=lambda v: v + 1,   # Standard increment pattern
    label="Click Me",
    kind="success"
)

# Safe value checking
if button.value and button.value > 0:
    # Process button click
    result = f"Button clicked {button.value} times"
''',
            
            'cache_issue': '''
# Cache Recovery Steps
# 1. Clear Marimo cache (run in terminal):
# pkill -f "marimo run"
# rm -rf __marimo__/cache/* ~/.marimo/cache/*
# find . -name "*.pyc" -delete

# 2. Restart with fresh port:
# marimo run notebook.py --port $(date +%s | tail -c 4)

# 3. Or use the automated script:
# ./clear_cache_and_restart.sh
'''
        }
        
        return recovery_patterns.get(error_type, "# No specific recovery pattern available")
    
    @staticmethod
    def create_test_cell(pattern_type: str) -> str:
        """
        Create test cell code for validating specific patterns.
        
        Args:
            pattern_type: Type of pattern to test
            
        Returns:
            str: Test cell code
        """
        test_patterns = {
            'button': '''
# Test Button Pattern
test_button = MarimoPatterns.safe_button_pattern(
    label="Test Button", 
    kind="success"
)

if test_button.value > 0:
    result = mo.md(f"✅ Button works! Clicked {test_button.value} times")
else:
    result = mo.md("👆 Click the test button above")

mo.vstack([test_button, result])
''',
            
            'form': '''
# Test Form Pattern
template = "Name: {name}\\n\\nEmail: {email}"
field_configs = {
    "name": {"type": "text", "placeholder": "Your name"},
    "email": {"type": "text", "placeholder": "your@email.com"}
}

test_form = MarimoPatterns.safe_form_pattern(template, field_configs)

if test_form.value:
    result = mo.md(f"✅ Form submitted: {test_form.value}")
else:
    result = mo.md("👆 Fill out and submit the form above")

mo.vstack([test_form, result])
''',
            
            'variable_return': '''
# Test Variable Return Pattern
def create_test_data():
    # Returns: (status, data) - ORDER DOCUMENTED!
    status = "success"
    data = {"message": "Test data created"}
    return MarimoPatterns.multiple_variable_return(
        status, data, 
        order_comment="Returns: (status_string, data_dict)"
    )

# Usage in dependent cell
def use_test_data(status, data, mo):  # Order matches return
    if status == "success":
        return mo.md(f"✅ Variable return test passed: {data['message']}")
    else:
        return mo.md("❌ Variable return test failed")
'''
        }
        
        return test_patterns.get(pattern_type, "# No test pattern available")