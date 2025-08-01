"""
Test cases for abstract base classes

This module tests the BaseModule and ConfigurableWidget abstract classes,
ensuring proper interface definitions and inheritance patterns.
"""

import pytest
from unittest.mock import Mock, patch
from typing import Dict, Any, List
import marimo as mo

from series.core.base_classes import BaseModule, ConfigurableWidget
from series.core.user_management import UserManager
from series.core.error_handler import ErrorHandler


class TestBaseModule:
    """Test suite for BaseModule abstract base class."""
    
    @pytest.fixture
    def mock_user_manager(self):
        """Create mock UserManager for testing."""
        return Mock(spec=UserManager)
    
    @pytest.fixture
    def mock_error_handler(self):
        """Create mock ErrorHandler for testing."""
        return Mock(spec=ErrorHandler)
    
    def test_abstract_methods_required(self, mock_user_manager, mock_error_handler):
        """Verify abstract methods cannot be instantiated without implementation."""
        with pytest.raises(TypeError):
            BaseModule(mock_user_manager, mock_error_handler)
    
    def test_concrete_implementation_works(self, mock_user_manager, mock_error_handler):
        """Test that concrete implementation can be instantiated."""
        
        class ConcreteModule(BaseModule):
            def render_content(self) -> mo.Html:
                return mo.md("Test content")
            
            def get_progress_data(self) -> Dict[str, Any]:
                return {"progress": 50}
            
            def load_progress_data(self, data: Dict[str, Any]) -> None:
                pass
            
            def validate_completion(self) -> bool:
                return True
        
        module = ConcreteModule(mock_user_manager, mock_error_handler)
        
        assert module.user_manager == mock_user_manager
        assert module.error_handler == mock_error_handler
        assert module.module_id == ""
        assert module.title == ""
        assert module.objectives == []
    
    def test_get_module_info(self, mock_user_manager, mock_error_handler):
        """Test module metadata retrieval."""
        
        class TestModule(BaseModule):
            def __init__(self, user_manager, error_handler):
                super().__init__(user_manager, error_handler)
                self.module_id = "test_module"
                self.title = "Test Module"
                self.description = "A test module"
                self.objectives = ["Learn testing", "Practice coding"]
                self.estimated_time_minutes = 60
            
            def render_content(self) -> mo.Html:
                return mo.md("Test")
            
            def get_progress_data(self) -> Dict[str, Any]:
                return {}
            
            def load_progress_data(self, data: Dict[str, Any]) -> None:
                pass
            
            def validate_completion(self) -> bool:
                return True
        
        module = TestModule(mock_user_manager, mock_error_handler)
        info = module.get_module_info()
        
        assert info['module_id'] == "test_module"
        assert info['title'] == "Test Module"
        assert info['description'] == "A test module"
        assert info['objectives'] == ["Learn testing", "Practice coding"]
        assert info['estimated_time_minutes'] == 60
    
    def test_handle_module_error_success(self, mock_user_manager, mock_error_handler):
        """Test successful error handling."""
        
        class TestModule(BaseModule):
            def render_content(self) -> mo.Html:
                return mo.md("Test")
            
            def get_progress_data(self) -> Dict[str, Any]:
                return {}
            
            def load_progress_data(self, data: Dict[str, Any]) -> None:
                pass
            
            def validate_completion(self) -> bool:
                return True
        
        module = TestModule(mock_user_manager, mock_error_handler)
        module.title = "Test Module"
        
        test_error = ValueError("Test error")
        mock_error_handler.handle_error.return_value = {
            'user_message': 'User-friendly error message'
        }
        
        result = module.handle_module_error(test_error, "test_context")
        
        # Verify error handler was called
        mock_error_handler.handle_error.assert_called_once_with(test_error, "test_context")
        
        # Result should be mo.Html with error message
        assert isinstance(result, type(mo.md("test")))
    
    def test_handle_module_error_fallback(self, mock_user_manager, mock_error_handler):
        """Test fallback error handling when error handler fails."""
        
        class TestModule(BaseModule):
            def render_content(self) -> mo.Html:
                return mo.md("Test")
            
            def get_progress_data(self) -> Dict[str, Any]:
                return {}
            
            def load_progress_data(self, data: Dict[str, Any]) -> None:
                pass
            
            def validate_completion(self) -> bool:
                return True
        
        module = TestModule(mock_user_manager, mock_error_handler)
        module.title = "Test Module"
        
        # Make error handler fail
        mock_error_handler.handle_error.side_effect = Exception("Handler failed")
        
        test_error = ValueError("Test error")
        result = module.handle_module_error(test_error, "test_context")
        
        # Should return fallback error message
        assert isinstance(result, type(mo.md("test")))


class TestConfigurableWidget:
    """Test suite for ConfigurableWidget abstract base class."""
    
    @pytest.fixture
    def mock_error_handler(self):
        """Create mock ErrorHandler for testing."""
        return Mock(spec=ErrorHandler)
    
    @pytest.fixture
    def sample_config(self):
        """Sample widget configuration for testing."""
        return {
            'widget_id': 'test_widget',
            'mobile_optimized': True,
            'accessible': True,
            'css_classes': ['test-class'],
            'label': 'Test Widget'
        }
    
    def test_abstract_methods_required(self, mock_error_handler, sample_config):
        """Verify abstract methods cannot be instantiated without implementation."""
        with pytest.raises(TypeError):
            ConfigurableWidget(sample_config, mock_error_handler)
    
    def test_concrete_implementation_works(self, mock_error_handler, sample_config):
        """Test that concrete implementation can be instantiated."""
        
        class ConcreteWidget(ConfigurableWidget):
            def create_widget(self) -> mo.ui:
                return mo.ui.button(value=0, label="Test")
            
            def get_responsive_layout(self) -> mo.Html:
                return mo.md("Test layout")
        
        widget = ConcreteWidget(sample_config, mock_error_handler)
        
        assert widget.config == sample_config
        assert widget.error_handler == mock_error_handler
        assert widget.mobile_optimized is True
        assert widget.accessible is True
        assert widget.widget_id == 'test_widget'
        assert widget.css_classes == ['test-class']
    
    def test_validate_config_success(self, mock_error_handler, sample_config):
        """Test successful configuration validation."""
        
        class TestWidget(ConfigurableWidget):
            def create_widget(self) -> mo.ui:
                return mo.ui.button(value=0, label="Test")
            
            def get_responsive_layout(self) -> mo.Html:
                return mo.md("Test")
            
            def get_required_config_keys(self) -> List[str]:
                return ['label']
        
        widget = TestWidget(sample_config, mock_error_handler)
        assert widget.validate_config() is True
    
    def test_validate_config_missing_required_key(self, mock_error_handler):
        """Test configuration validation with missing required key."""
        
        class TestWidget(ConfigurableWidget):
            def create_widget(self) -> mo.ui:
                return mo.ui.button(value=0, label="Test")
            
            def get_responsive_layout(self) -> mo.Html:
                return mo.md("Test")
            
            def get_required_config_keys(self) -> List[str]:
                return ['required_key']
        
        config = {'widget_id': 'test'}
        widget = TestWidget(config, mock_error_handler)
        
        assert widget.validate_config() is False
        mock_error_handler.handle_error.assert_called()
    
    def test_validate_config_exception_handling(self, mock_error_handler, sample_config):
        """Test configuration validation exception handling."""
        
        class TestWidget(ConfigurableWidget):
            def create_widget(self) -> mo.ui:
                return mo.ui.button(value=0, label="Test")
            
            def get_responsive_layout(self) -> mo.Html:
                return mo.md("Test")
            
            def get_required_config_keys(self) -> List[str]:
                raise Exception("Test exception")
        
        widget = TestWidget(sample_config, mock_error_handler)
        assert widget.validate_config() is False
        mock_error_handler.handle_error.assert_called()
    
    def test_apply_accessibility_features(self, mock_error_handler, sample_config):
        """Test accessibility feature application."""
        
        class TestWidget(ConfigurableWidget):
            def create_widget(self) -> mo.ui:
                return mo.ui.button(value=0, label="Test")
            
            def get_responsive_layout(self) -> mo.Html:
                return mo.md("Test")
        
        widget = TestWidget(sample_config, mock_error_handler)
        
        base_config = {'label': 'Test Button'}
        accessible_config = widget.apply_accessibility_features(base_config)
        
        assert accessible_config['aria_label'] == 'Test Button'
        assert accessible_config['keyboard_accessible'] is True
        assert accessible_config['min_touch_target'] == 44
    
    def test_apply_accessibility_features_disabled(self, mock_error_handler):
        """Test accessibility features when disabled."""
        
        class TestWidget(ConfigurableWidget):
            def create_widget(self) -> mo.ui:
                return mo.ui.button(value=0, label="Test")
            
            def get_responsive_layout(self) -> mo.Html:
                return mo.md("Test")
        
        config = {'accessible': False, 'widget_id': 'test'}
        widget = TestWidget(config, mock_error_handler)
        
        base_config = {'label': 'Test Button'}
        result_config = widget.apply_accessibility_features(base_config)
        
        # Should return unchanged config when accessibility is disabled
        assert result_config == base_config
    
    def test_handle_widget_error_success(self, mock_error_handler, sample_config):
        """Test successful widget error handling."""
        
        class TestWidget(ConfigurableWidget):
            def create_widget(self) -> mo.ui:
                return mo.ui.button(value=0, label="Test")
            
            def get_responsive_layout(self) -> mo.Html:
                return mo.md("Test")
        
        widget = TestWidget(sample_config, mock_error_handler)
        
        test_error = ValueError("Widget error")
        mock_error_handler.handle_error.return_value = {
            'user_message': 'Widget error message'
        }
        
        result = widget.handle_widget_error(test_error, "test_context")
        
        mock_error_handler.handle_error.assert_called_once_with(test_error, "test_context")
        assert isinstance(result, type(mo.md("test")))
    
    def test_handle_widget_error_fallback(self, mock_error_handler, sample_config):
        """Test fallback widget error handling."""
        
        class TestWidget(ConfigurableWidget):
            def create_widget(self) -> mo.ui:
                return mo.ui.button(value=0, label="Test")
            
            def get_responsive_layout(self) -> mo.Html:
                return mo.md("Test")
        
        widget = TestWidget(sample_config, mock_error_handler)
        
        # Make error handler fail
        mock_error_handler.handle_error.side_effect = Exception("Handler failed")
        
        test_error = ValueError("Widget error")
        result = widget.handle_widget_error(test_error, "test_context")
        
        # Should return fallback error message
        assert isinstance(result, type(mo.md("test")))
    
    def test_get_required_config_keys_default(self, mock_error_handler, sample_config):
        """Test default required config keys."""
        
        class TestWidget(ConfigurableWidget):
            def create_widget(self) -> mo.ui:
                return mo.ui.button(value=0, label="Test")
            
            def get_responsive_layout(self) -> mo.Html:
                return mo.md("Test")
        
        widget = TestWidget(sample_config, mock_error_handler)
        assert widget.get_required_config_keys() == []


class TestBaseClassInheritance:
    """Test inheritance patterns and interface compliance."""
    
    def test_module_inheritance_pattern(self):
        """Test proper module inheritance pattern."""
        
        class TestModule(BaseModule):
            def render_content(self) -> mo.Html:
                return mo.md("Content")
            
            def get_progress_data(self) -> Dict[str, Any]:
                return {"test": True}
            
            def load_progress_data(self, data: Dict[str, Any]) -> None:
                self.loaded_data = data
            
            def validate_completion(self) -> bool:
                return hasattr(self, 'loaded_data')
        
        user_manager = Mock(spec=UserManager)
        error_handler = Mock(spec=ErrorHandler)
        
        module = TestModule(user_manager, error_handler)
        
        # Test interface methods
        content = module.render_content()
        assert isinstance(content, type(mo.md("test")))
        
        progress = module.get_progress_data()
        assert progress == {"test": True}
        
        module.load_progress_data({"loaded": True})
        assert hasattr(module, 'loaded_data')
        
        assert module.validate_completion() is True
    
    def test_widget_inheritance_pattern(self):
        """Test proper widget inheritance pattern."""
        
        class TestWidget(ConfigurableWidget):
            def create_widget(self) -> mo.ui:
                return mo.ui.text(value="test")
            
            def get_responsive_layout(self) -> mo.Html:
                widget = self.create_widget()
                return mo.vstack([widget])
        
        error_handler = Mock(spec=ErrorHandler)
        config = {'widget_id': 'test_widget'}
        
        widget = TestWidget(config, error_handler)
        
        # Test interface methods
        ui_widget = widget.create_widget()
        assert hasattr(ui_widget, 'value')  # Basic UI widget check
        
        layout = widget.get_responsive_layout()
        assert isinstance(layout, type(mo.vstack([mo.md("test")])))


if __name__ == "__main__":
    pytest.main([__file__])