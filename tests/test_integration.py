"""
Integration tests for the Claude Code Learning Series

This module tests the integration between all core components,
ensuring they work together seamlessly and handle error scenarios properly.
"""

import pytest
import tempfile
import shutil
import json
from pathlib import Path
from unittest.mock import Mock, patch

from series.core.base_classes import BaseModule, ConfigurableWidget
from series.core.user_management import UserManager
from series.core.error_handler import ErrorHandler
from series.core.data_models import UserData, ProgressData
from series.utils.marimo_helpers import MarimoPatterns
from series.utils.cache_manager import CacheManager


@pytest.mark.integration
class TestCoreIntegration:
    """Integration tests for core system components."""
    
    @pytest.fixture
    def temp_data_dir(self):
        """Create temporary data directory for testing."""
        temp_dir = tempfile.mkdtemp()
        yield temp_dir
        shutil.rmtree(temp_dir, ignore_errors=True)
    
    @pytest.fixture
    def integrated_system(self, temp_data_dir):
        """Create integrated system with all core components."""
        user_manager = UserManager(data_dir=temp_data_dir)
        error_handler = ErrorHandler(log_file=f"{temp_data_dir}/errors.log")
        cache_manager = CacheManager(app_cache_dir=f"{temp_data_dir}/cache/")
        
        return {
            'user_manager': user_manager,
            'error_handler': error_handler,
            'cache_manager': cache_manager,
            'temp_dir': temp_data_dir
        }
    
    def test_user_manager_error_handler_integration(self, integrated_system):
        """Test UserManager properly integrates with ErrorHandler."""
        user_manager = integrated_system['user_manager']
        error_handler = integrated_system['error_handler']
        
        # Test successful user authentication
        email = "integration@example.com"
        result = user_manager.authenticate_user(email)
        
        assert result['authenticated'] is True
        
        # Test error handling integration by simulating corruption
        users_file = user_manager.users_file
        original_content = users_file.read_text()
        
        # Corrupt the file
        users_file.write_text("invalid json")
        
        # Error handler should catch and handle the corruption
        try:
            user_manager.authenticate_user("another@example.com")
            assert False, "Should have raised an error"
        except RuntimeError as e:
            # This demonstrates error handler integration
            assert "JSON file corrupted" in str(e)
        finally:
            # Restore file for cleanup
            users_file.write_text(original_content)
    
    def test_full_user_workflow_integration(self, integrated_system):
        """Test complete user workflow from authentication to progress tracking."""
        user_manager = integrated_system['user_manager']
        error_handler = integrated_system['error_handler']
        
        # Step 1: User authentication
        email = "workflow@example.com"
        auth_result = user_manager.authenticate_user(email)
        assert auth_result['authenticated'] is True
        assert auth_result['is_new_user'] is True
        
        # Step 2: Profile update
        profile_data = {
            'first_name': 'Integration',
            'last_name': 'Test',
            'experience_level': 'Intermediate',
            'learning_goals': 'Learn system integration'
        }
        
        profile_success = user_manager.update_user_profile(email, profile_data)
        assert profile_success is True
        
        # Step 3: Progress tracking
        module_id = "module_01_integration_test"
        progress_data = {
            'completion_percentage': 75.0,
            'activities_completed': ['intro', 'practice', 'quiz'],
            'time_spent_minutes': 120,
            'quiz_scores': {'quiz1': 85.0, 'quiz2': 92.0}
        }
        
        user_manager.save_user_progress(email, module_id, progress_data)
        
        # Step 4: Verify complete data persistence
        user_data = user_manager.get_user_data(email)
        assert user_data['first_name'] == 'Integration'
        assert user_data['experience_level'] == 'Intermediate'
        
        loaded_progress = user_manager.load_user_progress(email, module_id)
        assert loaded_progress['completion_percentage'] == 75.0
        assert len(loaded_progress['activities_completed']) == 3
        assert loaded_progress['quiz_scores']['quiz1'] == 85.0
    
    def test_error_recovery_integration(self, integrated_system):
        """Test error recovery mechanisms across components."""
        user_manager = integrated_system['user_manager']
        error_handler = integrated_system['error_handler']
        cache_manager = integrated_system['cache_manager']
        
        # Test cache-related error recovery
        test_error = Exception("'dict' object has no attribute '_clone'")
        error_info = error_handler.handle_error(test_error, "integration_test")
        
        assert error_info['category'] == 'form_pattern'
        assert 'batch pattern' in error_info['user_message'].lower()
        
        # Test cache clearing integration
        cache_result = cache_manager.clear_marimo_cache()
        
        # Should provide comprehensive feedback
        assert 'success' in cache_result
        assert 'cleared_paths' in cache_result
        assert 'recommendations' in cache_result
    
    def test_marimo_patterns_integration(self, integrated_system):
        """Test Marimo patterns work without errors in integrated environment."""
        error_handler = integrated_system['error_handler']
        
        try:
            # Test safe button pattern
            button = MarimoPatterns.safe_button_pattern("Integration Test", kind="success")
            assert hasattr(button, 'value')
            assert button.value == 0  # Initial value should be 0
            
            # Test safe form pattern
            template = "Name: {name}\\n\\nEmail: {email}"
            field_configs = {
                "name": {"type": "text", "placeholder": "Your name"},
                "email": {"type": "text", "placeholder": "your@email.com"}
            }
            
            form = MarimoPatterns.safe_form_pattern(template, field_configs)
            assert hasattr(form, 'value')  # Form should have value attribute
            
            # Test variable return patterns
            test_data = {"key": "value"}
            single_return = MarimoPatterns.single_variable_return(test_data, "test_data")
            assert isinstance(single_return, tuple)
            assert len(single_return) == 1
            
            multiple_return = MarimoPatterns.multiple_variable_return(
                "status", {"data": "test"}, 
                order_comment="Returns: (status, data)"
            )
            assert isinstance(multiple_return, tuple)
            assert len(multiple_return) == 2
            
        except Exception as e:
            # If any patterns fail, log through error handler
            error_info = error_handler.handle_error(e, "marimo_patterns_integration")
            pytest.fail(f"Marimo patterns failed: {error_info['user_message']}")
    
    def test_cache_management_integration(self, integrated_system):
        """Test cache management integration with other components."""
        cache_manager = integrated_system['cache_manager']
        error_handler = integrated_system['error_handler']
        
        # Test application caching
        def expensive_computation():
            return sum(range(1000))
        
        # First call should compute
        result1 = cache_manager.get_cached_data("test_computation", expensive_computation)
        assert result1 == sum(range(1000))
        
        # Second call should use cache
        result2 = cache_manager.get_cached_data("test_computation", expensive_computation)
        assert result1 == result2
        
        # Test cache statistics
        stats = cache_manager.get_cache_statistics()
        assert stats['performance']['cache_hits'] >= 1
        assert stats['performance']['total_requests'] >= 2
        
        # Test cache clearing
        clear_result = cache_manager.clear_application_cache()
        assert clear_result['success'] is True
    
    def test_data_validation_integration(self, integrated_system):
        """Test data validation integration across all components."""
        user_manager = integrated_system['user_manager']
        error_handler = integrated_system['error_handler']
        
        # Test user data validation through UserManager
        email = "validation@example.com"
        user_manager.authenticate_user(email)
        
        # Test valid profile update
        valid_profile = {
            'first_name': 'Valid',
            'experience_level': 'Advanced',
            'total_time_minutes': 300
        }
        
        success = user_manager.update_user_profile(email, valid_profile)
        assert success is True
        
        # Test invalid profile update (should be caught by validation)
        invalid_profile = {
            'total_time_minutes': -50  # Negative time not allowed
        }
        
        with pytest.raises(ValueError) as exc_info:
            user_manager.update_user_profile(email, invalid_profile)
        
        assert "Invalid profile data" in str(exc_info.value)
        
        # Test progress data validation
        valid_progress = {
            'completion_percentage': 85.0,
            'time_spent_minutes': 90,
            'quiz_scores': {'quiz1': 88.5}
        }
        
        # Should not raise error
        user_manager.save_user_progress(email, "module_01_test", valid_progress)
        
        # Invalid progress should raise error
        invalid_progress = {
            'completion_percentage': 150.0  # Over 100%
        }
        
        with pytest.raises(ValueError):
            user_manager.save_user_progress(email, "module_01_test", invalid_progress)
    
    def test_concurrent_operations_integration(self, integrated_system):
        """Test concurrent operations across integrated components."""
        import threading
        import time
        
        user_manager = integrated_system['user_manager']
        cache_manager = integrated_system['cache_manager']
        
        results = []
        
        def user_operations(user_id):
            try:
                email = f"concurrent{user_id}@example.com"
                
                # Authenticate user
                auth_result = user_manager.authenticate_user(email)
                
                # Cache some data
                def compute_data():
                    return {"user_id": user_id, "data": list(range(user_id * 10))}
                
                cached_data = cache_manager.get_cached_data(f"user_{user_id}", compute_data)
                
                results.append({
                    'user_id': user_id,
                    'authenticated': auth_result['authenticated'],
                    'cached_data_size': len(cached_data['data'])
                })
                
            except Exception as e:
                results.append({'user_id': user_id, 'error': str(e)})
        
        # Create multiple threads
        threads = []
        for i in range(5):
            thread = threading.Thread(target=user_operations, args=(i,))
            threads.append(thread)
        
        # Start all threads
        for thread in threads:
            thread.start()
        
        # Wait for completion
        for thread in threads:
            thread.join()
        
        # Verify all operations succeeded
        assert len(results) == 5
        for result in results:
            assert 'error' not in result, f"Concurrent operation failed: {result}"
            assert result['authenticated'] is True
            assert result['cached_data_size'] == result['user_id'] * 10
    
    def test_system_statistics_integration(self, integrated_system):
        """Test system-wide statistics collection."""
        user_manager = integrated_system['user_manager']
        cache_manager = integrated_system['cache_manager']
        
        # Create test data
        emails = ["stats1@example.com", "stats2@example.com", "stats3@example.com"]
        
        for i, email in enumerate(emails):
            # Authenticate users
            user_manager.authenticate_user(email)
            
            # Update profiles with varying data
            user_manager.update_user_profile(email, {
                'first_name': f'User{i}',
                'total_time_minutes': (i + 1) * 60,
                'modules_completed': [f'module_0{j}' for j in range(1, i + 2)]
            })
            
            # Add progress data
            user_manager.save_user_progress(email, f"module_01_test", {
                'completion_percentage': (i + 1) * 25.0,
                'time_spent_minutes': (i + 1) * 30
            })
        
        # Get comprehensive statistics
        user_stats = user_manager.get_user_statistics()
        cache_stats = cache_manager.get_cache_statistics()
        
        # Verify user statistics
        assert user_stats['total_users'] == 3
        assert user_stats['total_learning_time_minutes'] == 360  # 60 + 120 + 180
        assert user_stats['total_modules_completed'] == 6  # 1 + 2 + 3
        assert user_stats['average_time_per_user'] == 120.0  # 360 / 3
        
        # Verify cache statistics structure
        assert 'performance' in cache_stats
        assert 'storage' in cache_stats
        assert 'recovery' in cache_stats
        assert 'errors' in cache_stats


@pytest.mark.integration
class TestModuleImplementationBase:
    """Test base module implementation patterns."""
    
    def test_concrete_module_implementation(self):
        """Test that concrete module implementations work correctly."""
        
        class TestModule(BaseModule):
            def __init__(self, user_manager, error_handler):
                super().__init__(user_manager, error_handler)
                self.module_id = "test_integration_module"
                self.title = "Integration Test Module"
                self.objectives = ["Test integration", "Verify functionality"]
                self.description = "A module for integration testing"
                self.estimated_time_minutes = 60
            
            def render_content(self):
                try:
                    # Use safe Marimo patterns
                    button = MarimoPatterns.safe_button_pattern("Test Button")
                    form_template = "Name: {name}"
                    form_fields = {"name": {"type": "text", "placeholder": "Enter name"}}
                    form = MarimoPatterns.safe_form_pattern(form_template, form_fields)
                    
                    # Use mock mo.vstack for testing
                    from unittest.mock import Mock
                    mock_vstack = Mock()
                    mock_vstack.return_value = "mocked_content"
                    
                    with patch('marimo.vstack', mock_vstack):
                        import marimo as mo
                        return mo.vstack([button, form])
                    
                except Exception as e:
                    return self.handle_module_error(e, "render_content")
            
            def get_progress_data(self):
                return {
                    'module_id': self.module_id,
                    'completion_percentage': 0.0,
                    'activities_completed': [],
                    'time_spent_minutes': 0
                }
            
            def load_progress_data(self, data):
                self.loaded_progress = data
            
            def validate_completion(self):
                return hasattr(self, 'loaded_progress')
        
        # Create test environment
        mock_user_manager = Mock()
        mock_error_handler = Mock()
        mock_error_handler.handle_error.return_value = {'user_message': 'Test error handled'}
        
        # Test module creation and functionality
        module = TestModule(mock_user_manager, mock_error_handler)
        
        # Test module info
        info = module.get_module_info()
        assert info['module_id'] == "test_integration_module"
        assert info['title'] == "Integration Test Module"
        assert len(info['objectives']) == 2
        
        # Test progress operations
        progress_data = module.get_progress_data()
        assert progress_data['module_id'] == "test_integration_module"
        
        module.load_progress_data({'test': 'data'})
        assert module.validate_completion() is True
        
        # Test content rendering (will use mocked components)
        try:
            content = module.render_content()
            # Should not raise exception due to proper error handling
        except Exception as e:
            pytest.fail(f"Module render_content should handle errors gracefully: {e}")


@pytest.mark.integration
class TestSystemRobustness:
    """Test system robustness under various conditions."""
    
    @pytest.fixture
    def temp_data_dir(self):
        """Create temporary data directory for testing."""
        temp_dir = tempfile.mkdtemp()
        yield temp_dir
        shutil.rmtree(temp_dir, ignore_errors=True)
    
    def test_system_recovery_from_corruption(self, temp_data_dir):
        """Test system recovery from various types of data corruption."""
        user_manager = UserManager(data_dir=temp_data_dir)
        error_handler = ErrorHandler(log_file=f"{temp_data_dir}/errors.log")
        
        # Create initial valid data
        email = "recovery@example.com"
        user_manager.authenticate_user(email)
        
        # Create backup before corruption
        backup_path = user_manager.backup_all_data()
        
        # Corrupt users file
        user_manager.users_file.write_text("corrupted json data")
        
        # System should handle corruption gracefully
        try:
            user_manager.authenticate_user("new@example.com")
            assert False, "Should have detected corruption"
        except RuntimeError as e:
            assert "JSON file corrupted" in str(e)
        
        # Test recovery from backup
        recovery_success = user_manager.restore_from_backup(backup_path)
        assert recovery_success is True
        
        # Verify system is functional after recovery
        recovered_user = user_manager.get_user_data(email)
        assert recovered_user is not None
        assert recovered_user['email'] == email
    
    def test_system_under_load(self, temp_data_dir):
        """Test system behavior under simulated load."""
        user_manager = UserManager(data_dir=temp_data_dir)
        cache_manager = CacheManager(app_cache_dir=f"{temp_data_dir}/cache/")
        
        # Simulate high user load
        num_users = 50
        emails = [f"load_test_{i}@example.com" for i in range(num_users)]
        
        # Authenticate all users
        for email in emails:
            result = user_manager.authenticate_user(email)
            assert result['authenticated'] is True
        
        # Add progress data for all users
        for i, email in enumerate(emails):
            progress_data = {
                'completion_percentage': (i % 10) * 10,
                'time_spent_minutes': i * 5,
                'activities_completed': [f'activity_{j}' for j in range(i % 5)]
            }
            user_manager.save_user_progress(email, "module_01_load_test", progress_data)
        
        # Cache many computations
        for i in range(20):
            def computation():
                return [j * i for j in range(100)]
            
            result = cache_manager.get_cached_data(f"computation_{i}", computation)
            assert len(result) == 100
        
        # Verify system statistics are reasonable
        user_stats = user_manager.get_user_statistics()
        cache_stats = cache_manager.get_cache_statistics()
        
        assert user_stats['total_users'] == num_users
        assert cache_stats['performance']['total_requests'] >= 20
        
        # Verify system remains responsive
        new_user_result = user_manager.authenticate_user("final_test@example.com")
        assert new_user_result['authenticated'] is True


if __name__ == "__main__":
    pytest.main([__file__])