"""
Test cases for user management system

This module tests the UserManager class including email authentication,
JSON persistence, progress tracking, and error handling scenarios.
"""

import pytest
import json
import tempfile
import shutil
from pathlib import Path
from unittest.mock import Mock, patch
from datetime import datetime

from series.core.user_management import UserManager
from series.core.data_models import UserData, ProgressData
from pydantic import ValidationError


class TestUserManager:
    """Test suite for UserManager class."""
    
    @pytest.fixture
    def temp_data_dir(self):
        """Create temporary data directory for testing."""
        temp_dir = tempfile.mkdtemp()
        yield temp_dir
        shutil.rmtree(temp_dir, ignore_errors=True)
    
    @pytest.fixture
    def user_manager(self, temp_data_dir):
        """Create UserManager instance with temporary directory."""
        return UserManager(data_dir=temp_data_dir)
    
    def test_initialization(self, temp_data_dir):
        """Test UserManager initialization."""
        user_manager = UserManager(data_dir=temp_data_dir)
        
        # Check directory structure creation
        assert user_manager.data_dir.exists()
        assert user_manager.users_file.exists()
        assert user_manager.progress_file.exists()
        assert user_manager.backup_dir.exists()
        assert user_manager.uploads_dir.exists()
        
        # Check initial file contents
        users_data = json.loads(user_manager.users_file.read_text())
        progress_data = json.loads(user_manager.progress_file.read_text())
        
        assert users_data == {}
        assert progress_data == {}
    
    def test_authenticate_user_new_user(self, user_manager):
        """Test authenticating a new user."""
        email = "newuser@example.com"
        result = user_manager.authenticate_user(email)
        
        assert result['authenticated'] is True
        assert result['is_new_user'] is True
        assert result['user_data']['email'] == email
        assert result['user_data']['first_name'] == "New User"
        
        # Check user was saved to file
        users_data = json.loads(user_manager.users_file.read_text())
        assert email in users_data
        
        # Check upload directory was created
        upload_dir = user_manager.uploads_dir / email.replace('@', '_at_').replace('.', '_dot_')
        assert upload_dir.exists()
    
    def test_authenticate_user_existing_user(self, user_manager):
        """Test authenticating an existing user."""
        email = "existing@example.com"
        
        # First authentication (creates user)
        first_result = user_manager.authenticate_user(email)
        first_login_time = first_result['user_data']['last_login']
        
        # Second authentication (existing user)
        second_result = user_manager.authenticate_user(email)
        
        assert second_result['authenticated'] is True
        assert second_result['is_new_user'] is False
        assert second_result['user_data']['email'] == email
        
        # Last login should be updated
        assert second_result['user_data']['last_login'] != first_login_time
    
    def test_authenticate_user_invalid_email(self, user_manager):
        """Test authenticating with invalid email."""
        with pytest.raises(ValueError) as exc_info:
            user_manager.authenticate_user("invalid-email")
        
        assert "Invalid email format" in str(exc_info.value)
    
    def test_update_user_profile_success(self, user_manager):
        """Test successful user profile update."""
        email = "test@example.com"
        
        # Create user first
        user_manager.authenticate_user(email)
        
        # Update profile
        profile_updates = {
            'first_name': 'John',
            'last_name': 'Doe',
            'experience_level': 'Intermediate',
            'learning_goals': 'Learn advanced features'
        }
        
        result = user_manager.update_user_profile(email, profile_updates)
        assert result is True
        
        # Verify updates were saved
        user_data = user_manager.get_user_data(email)
        assert user_data['first_name'] == 'John'
        assert user_data['last_name'] == 'Doe'
        assert user_data['experience_level'] == 'Intermediate'
        assert user_data['learning_goals'] == 'Learn advanced features'
    
    def test_update_user_profile_user_not_found(self, user_manager):
        """Test updating profile for non-existent user."""
        with pytest.raises(ValueError) as exc_info:
            user_manager.update_user_profile("nonexistent@example.com", {'first_name': 'John'})
        
        assert "User nonexistent@example.com not found" in str(exc_info.value)
    
    def test_update_user_profile_invalid_data(self, user_manager):
        """Test updating profile with invalid data."""
        email = "test@example.com"
        
        # Create user first
        user_manager.authenticate_user(email)
        
        # Try to update with invalid data
        with pytest.raises(ValueError) as exc_info:
            user_manager.update_user_profile(email, {'total_time_minutes': -10})
        
        assert "Invalid profile data" in str(exc_info.value)
    
    def test_save_user_progress_success(self, user_manager):
        """Test successful progress saving."""
        email = "test@example.com"
        module_id = "module_01_test"
        
        progress_data = {
            'completion_percentage': 75.5,
            'activities_completed': ['activity1', 'activity2'],
            'time_spent_minutes': 120
        }
        
        user_manager.save_user_progress(email, module_id, progress_data)
        
        # Verify progress was saved
        progress_records = json.loads(user_manager.progress_file.read_text())
        assert email in progress_records
        assert module_id in progress_records[email]
        
        saved_progress = progress_records[email][module_id]
        assert saved_progress['completion_percentage'] == 75.5
        assert saved_progress['activities_completed'] == ['activity1', 'activity2']
        assert saved_progress['time_spent_minutes'] == 120
    
    def test_save_user_progress_invalid_data(self, user_manager):
        """Test saving progress with invalid data."""
        email = "test@example.com"
        module_id = "module_01_test"
        
        invalid_progress = {
            'completion_percentage': 150.0  # Invalid percentage
        }
        
        with pytest.raises(ValueError) as exc_info:
            user_manager.save_user_progress(email, module_id, invalid_progress)
        
        assert "Invalid progress data" in str(exc_info.value)
    
    def test_load_user_progress_specific_module(self, user_manager):
        """Test loading progress for specific module."""
        email = "test@example.com"
        module_id = "module_01_test"
        
        # Save some progress first
        progress_data = {
            'completion_percentage': 80.0,
            'time_spent_minutes': 90
        }
        user_manager.save_user_progress(email, module_id, progress_data)
        
        # Load specific module progress
        loaded_progress = user_manager.load_user_progress(email, module_id)
        
        assert loaded_progress['completion_percentage'] == 80.0
        assert loaded_progress['time_spent_minutes'] == 90
    
    def test_load_user_progress_all_modules(self, user_manager):
        """Test loading progress for all modules."""
        email = "test@example.com"
        
        # Save progress for multiple modules
        user_manager.save_user_progress(email, "module_01_test", {'completion_percentage': 50.0})
        user_manager.save_user_progress(email, "module_02_test", {'completion_percentage': 75.0})
        
        # Load all progress
        all_progress = user_manager.load_user_progress(email)
        
        assert "module_01_test" in all_progress
        assert "module_02_test" in all_progress
        assert all_progress["module_01_test"]['completion_percentage'] == 50.0
        assert all_progress["module_02_test"]['completion_percentage'] == 75.0
    
    def test_load_user_progress_no_data(self, user_manager):
        """Test loading progress for user with no data."""
        progress = user_manager.load_user_progress("nonexistent@example.com")
        assert progress == {}
    
    def test_get_user_data_success(self, user_manager):
        """Test successful user data retrieval."""
        email = "test@example.com"
        
        # Create user first
        user_manager.authenticate_user(email)
        
        # Get user data
        user_data = user_manager.get_user_data(email)
        
        assert user_data is not None
        assert user_data['email'] == email
        assert 'registration_date' in user_data
    
    def test_get_user_data_not_found(self, user_manager):
        """Test getting data for non-existent user."""
        user_data = user_manager.get_user_data("nonexistent@example.com")
        assert user_data is None
    
    def test_get_all_users(self, user_manager):
        """Test getting all registered users."""
        # Create multiple users
        emails = ["user1@example.com", "user2@example.com", "user3@example.com"]
        for email in emails:
            user_manager.authenticate_user(email)
        
        all_users = user_manager.get_all_users()
        
        assert len(all_users) == 3
        for email in emails:
            assert email in all_users
    
    def test_delete_user_success(self, user_manager):
        """Test successful user deletion."""
        email = "test@example.com"
        
        # Create user and add some progress
        user_manager.authenticate_user(email)
        user_manager.save_user_progress(email, "module_01_test", {'completion_percentage': 50.0})
        
        # Delete user
        result = user_manager.delete_user(email)
        assert result is True
        
        # Verify user was removed
        assert user_manager.get_user_data(email) is None
        
        # Verify progress was removed
        progress = user_manager.load_user_progress(email)
        assert progress == {}
    
    def test_delete_user_not_found(self, user_manager):
        """Test deleting non-existent user."""
        result = user_manager.delete_user("nonexistent@example.com")
        assert result is False
    
    def test_get_user_statistics(self, user_manager):
        """Test user statistics calculation."""
        # Create multiple users with different activity levels
        current_date = datetime.now().isoformat()
        old_date = "2024-01-01T00:00:00"
        
        # Active user
        user_manager.authenticate_user("active@example.com")
        
        # Inactive user (simulate old login)
        user_manager.authenticate_user("inactive@example.com")
        users_data = json.loads(user_manager.users_file.read_text())
        users_data["inactive@example.com"]["last_login"] = old_date
        user_manager._safe_json_write(user_manager.users_file, users_data)
        
        # User with progress and time
        user_manager.authenticate_user("productive@example.com")
        users_data = json.loads(user_manager.users_file.read_text())
        users_data["productive@example.com"]["total_time_minutes"] = 120
        users_data["productive@example.com"]["modules_completed"] = ["module_01_test"]
        user_manager._safe_json_write(user_manager.users_file, users_data)
        
        stats = user_manager.get_user_statistics()
        
        assert stats['total_users'] == 3
        assert stats['active_users_this_month'] >= 2  # active and productive users
        assert stats['total_learning_time_minutes'] == 120
        assert stats['total_modules_completed'] == 1
        assert stats['average_time_per_user'] == 40.0  # 120 / 3
        assert stats['completion_rate'] == 1.0 / 3  # 1 completion / 3 users
    
    def test_backup_all_data(self, user_manager):
        """Test creating comprehensive data backup."""
        # Create some test data
        user_manager.authenticate_user("test@example.com")
        user_manager.save_user_progress("test@example.com", "module_01_test", {'completion_percentage': 75.0})
        
        # Create backup
        backup_path = user_manager.backup_all_data()
        
        assert Path(backup_path).exists()
        
        # Verify backup contents
        with open(backup_path, 'r') as f:
            backup_data = json.load(f)
        
        assert 'backup_timestamp' in backup_data
        assert 'users' in backup_data
        assert 'progress' in backup_data
        assert 'metadata' in backup_data
        
        assert "test@example.com" in backup_data['users']
        assert "test@example.com" in backup_data['progress']
        assert backup_data['metadata']['total_users'] == 1
    
    def test_restore_from_backup(self, user_manager):
        """Test restoring data from backup."""
        # Create original data
        user_manager.authenticate_user("original@example.com")
        
        # Create backup
        backup_path = user_manager.backup_all_data()
        
        # Add new data after backup
        user_manager.authenticate_user("new@example.com")
        
        # Restore from backup
        result = user_manager.restore_from_backup(backup_path)
        assert result is True
        
        # Verify restoration
        users = user_manager.get_all_users()
        assert "original@example.com" in users
        assert "new@example.com" not in users  # Should be removed by restore
    
    def test_restore_from_backup_invalid_file(self, user_manager):
        """Test restoring from invalid backup file."""
        with pytest.raises(RuntimeError) as exc_info:
            user_manager.restore_from_backup("nonexistent_backup.json")
        
        assert "Failed to restore from backup" in str(exc_info.value)
    
    def test_json_file_corruption_recovery(self, user_manager):
        """Test recovery from JSON file corruption."""
        email = "test@example.com"
        
        # Create user first
        user_manager.authenticate_user(email)
        
        # Corrupt the users file
        user_manager.users_file.write_text("invalid json content")
        
        # Try to authenticate again - should handle corruption
        with pytest.raises(RuntimeError) as exc_info:
            user_manager.authenticate_user("another@example.com")
        
        assert "JSON file corrupted" in str(exc_info.value)
    
    def test_concurrent_access_safety(self, user_manager):
        """Test thread safety of concurrent operations."""
        import threading
        import time
        
        emails = [f"user{i}@example.com" for i in range(10)]
        threads = []
        results = []
        
        def authenticate_user(email):
            try:
                result = user_manager.authenticate_user(email)
                results.append((email, result['authenticated']))
            except Exception as e:
                results.append((email, False, str(e)))
        
        # Create multiple threads
        for email in emails:
            thread = threading.Thread(target=authenticate_user, args=(email,))
            threads.append(thread)
        
        # Start all threads
        for thread in threads:
            thread.start()
        
        # Wait for completion
        for thread in threads:
            thread.join()
        
        # Verify all authentications succeeded
        assert len(results) == 10
        for result in results:
            if len(result) == 2:
                email, authenticated = result
                assert authenticated is True
            else:
                # If there was an exception, fail the test
                pytest.fail(f"Authentication failed: {result}")
    
    def test_file_permission_error_handling(self, user_manager):
        """Test handling of file permission errors."""
        email = "test@example.com"
        
        # Create user first
        user_manager.authenticate_user(email)
        
        # Make file read-only to simulate permission error
        user_manager.users_file.chmod(0o444)
        
        try:
            # Try to authenticate another user (requires write)
            with pytest.raises(RuntimeError):
                user_manager.authenticate_user("another@example.com")
        finally:
            # Restore permissions for cleanup
            user_manager.users_file.chmod(0o644)
    
    def test_data_directory_creation(self, temp_data_dir):
        """Test automatic data directory creation."""
        # Remove the data directory
        data_dir = Path(temp_data_dir) / "subdir" / "data"
        
        # UserManager should create it automatically
        user_manager = UserManager(data_dir=str(data_dir))
        
        assert data_dir.exists()
        assert user_manager.users_file.exists()
        assert user_manager.progress_file.exists()


class TestUserManagerEdgeCases:
    """Test edge cases and error scenarios."""
    
    @pytest.fixture
    def temp_data_dir(self):
        """Create temporary data directory for testing."""
        temp_dir = tempfile.mkdtemp()
        yield temp_dir
        shutil.rmtree(temp_dir, ignore_errors=True)
    
    def test_empty_email_handling(self, temp_data_dir):
        """Test handling of empty or whitespace-only email."""
        user_manager = UserManager(data_dir=temp_data_dir)
        
        with pytest.raises(ValueError):
            user_manager.authenticate_user("")
        
        with pytest.raises(ValueError):
            user_manager.authenticate_user("   ")
    
    def test_very_long_email_handling(self, temp_data_dir):
        """Test handling of very long email addresses."""
        user_manager = UserManager(data_dir=temp_data_dir)
        
        # Create email longer than RFC limit
        long_email = "a" * 250 + "@example.com"
        
        with pytest.raises(ValueError):
            user_manager.authenticate_user(long_email)
    
    def test_special_characters_in_email(self, temp_data_dir):
        """Test handling of special characters in email addresses."""
        user_manager = UserManager(data_dir=temp_data_dir)
        
        # Valid email with special characters
        special_email = "user+tag@sub.domain.com"
        result = user_manager.authenticate_user(special_email)
        
        assert result['authenticated'] is True
        assert result['user_data']['email'] == special_email
    
    def test_large_progress_data_handling(self, temp_data_dir):
        """Test handling of large progress data structures."""
        user_manager = UserManager(data_dir=temp_data_dir)
        
        email = "test@example.com"
        module_id = "module_01_test"
        
        # Create large progress data
        large_progress = {
            'completion_percentage': 50.0,
            'activities_completed': [f'activity_{i}' for i in range(1000)],
            'custom_data': {f'key_{i}': f'value_{i}' for i in range(100)}
        }
        
        # Should handle large data without issues
        user_manager.save_user_progress(email, module_id, large_progress)
        
        loaded_progress = user_manager.load_user_progress(email, module_id)
        assert len(loaded_progress['activities_completed']) == 1000
        assert len(loaded_progress['custom_data']) == 100
    
    def test_unicode_handling(self, temp_data_dir):
        """Test handling of Unicode characters in user data."""
        user_manager = UserManager(data_dir=temp_data_dir)
        
        email = "tëst@exämple.com"  # Unicode characters
        
        # Should handle Unicode email addresses
        result = user_manager.authenticate_user(email)
        assert result['authenticated'] is True
        
        # Update with Unicode profile data
        unicode_profile = {
            'first_name': 'Jöhn',
            'last_name': 'Döe',
            'learning_goals': 'Lëarn ünïcodë händlïng'
        }
        
        success = user_manager.update_user_profile(email, unicode_profile)
        assert success is True
        
        # Verify Unicode data was saved correctly
        user_data = user_manager.get_user_data(email)
        assert user_data['first_name'] == 'Jöhn'
        assert user_data['learning_goals'] == 'Lëarn ünïcodë händlïng'


if __name__ == "__main__":
    pytest.main([__file__])