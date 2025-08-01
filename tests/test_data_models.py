"""
Test cases for Pydantic data models

This module tests all data models for proper validation, serialization,
and error handling in various scenarios.
"""

import pytest
from datetime import datetime
from pydantic import ValidationError

from series.core.data_models import (
    UserData, ProgressData, ModuleConfig, ErrorLogEntry,
    ExperienceLevel, ActivityStatus
)


class TestUserData:
    """Test suite for UserData model."""
    
    def test_valid_user_data_creation(self):
        """Test creating valid user data."""
        user_data = UserData(
            email="test@example.com",
            first_name="John",
            last_name="Doe",
            registration_date=datetime.now().isoformat()
        )
        
        assert user_data.email == "test@example.com"
        assert user_data.first_name == "John"
        assert user_data.last_name == "Doe"
        assert user_data.experience_level == ExperienceLevel.BEGINNER
        assert user_data.total_time_minutes == 0
        assert user_data.modules_completed == []
    
    def test_email_validation_and_normalization(self):
        """Test email validation and lowercase normalization."""
        user_data = UserData(
            email="TEST@EXAMPLE.COM",
            first_name="John",
            registration_date=datetime.now().isoformat()
        )
        
        assert user_data.email == "test@example.com"
    
    def test_invalid_email_format(self):
        """Test invalid email format validation."""
        with pytest.raises(ValidationError) as exc_info:
            UserData(
                email="invalid-email",
                first_name="John",
                registration_date=datetime.now().isoformat()
            )
        
        assert "Invalid email format" in str(exc_info.value)
    
    def test_email_too_long(self):
        """Test email length validation."""
        long_email = "a" * 250 + "@example.com"
        
        with pytest.raises(ValidationError) as exc_info:
            UserData(
                email=long_email,
                first_name="John",
                registration_date=datetime.now().isoformat()
            )
        
        assert "Email address too long" in str(exc_info.value)
    
    def test_name_validation_success(self):
        """Test successful name validation."""
        user_data = UserData(
            email="test@example.com",
            first_name="Jean-Luc",
            last_name="O'Connor",
            registration_date=datetime.now().isoformat()
        )
        
        assert user_data.first_name == "Jean-Luc"
        assert user_data.last_name == "O'Connor"
    
    def test_name_validation_invalid_characters(self):
        """Test name validation with invalid characters."""
        with pytest.raises(ValidationError) as exc_info:
            UserData(
                email="test@example.com",
                first_name="John123",
                registration_date=datetime.now().isoformat()
            )
        
        assert "Name contains invalid characters" in str(exc_info.value)
    
    def test_name_validation_empty_string(self):
        """Test name validation with empty string."""
        with pytest.raises(ValidationError) as exc_info:
            UserData(
                email="test@example.com",
                first_name="   ",
                registration_date=datetime.now().isoformat()
            )
        
        assert "Name cannot be empty" in str(exc_info.value)
    
    def test_date_validation_success(self):
        """Test successful date validation."""
        iso_date = datetime.now().isoformat()
        user_data = UserData(
            email="test@example.com",
            first_name="John",
            registration_date=iso_date,
            last_login=iso_date
        )
        
        assert user_data.registration_date == iso_date
        assert user_data.last_login == iso_date
    
    def test_date_validation_invalid_format(self):
        """Test date validation with invalid format."""
        with pytest.raises(ValidationError) as exc_info:
            UserData(
                email="test@example.com",
                first_name="John",
                registration_date="2025-13-45"  # Invalid date
            )
        
        assert "Date must be in ISO format" in str(exc_info.value)
    
    def test_time_validation_success(self):
        """Test successful time validation."""
        user_data = UserData(
            email="test@example.com",
            first_name="John",
            registration_date=datetime.now().isoformat(),
            total_time_minutes=120
        )
        
        assert user_data.total_time_minutes == 120
    
    def test_time_validation_negative(self):
        """Test time validation with negative value."""
        with pytest.raises(ValidationError) as exc_info:
            UserData(
                email="test@example.com",
                first_name="John",
                registration_date=datetime.now().isoformat(),
                total_time_minutes=-10
            )
        
        assert "Time cannot be negative" in str(exc_info.value)
    
    def test_time_validation_too_large(self):
        """Test time validation with unreasonably large value."""
        with pytest.raises(ValidationError) as exc_info:
            UserData(
                email="test@example.com",
                first_name="John",
                registration_date=datetime.now().isoformat(),
                total_time_minutes=600000  # More than a year
            )
        
        assert "Time cannot exceed one year" in str(exc_info.value)
    
    def test_optional_fields_defaults(self):
        """Test optional fields have correct defaults."""
        user_data = UserData(
            email="test@example.com",
            first_name="John",
            registration_date=datetime.now().isoformat()
        )
        
        assert user_data.last_name is None
        assert user_data.last_login is None
        assert user_data.preferences == {}
        assert user_data.learning_goals is None
        assert user_data.experience_level == ExperienceLevel.BEGINNER
        assert user_data.total_time_minutes == 0
        assert user_data.modules_completed == []


class TestProgressData:
    """Test suite for ProgressData model."""
    
    def test_valid_progress_data_creation(self):
        """Test creating valid progress data."""
        progress_data = ProgressData(
            user_email="test@example.com",
            module_id="module_01_foundations",
            completion_percentage=75.5,
            last_activity=datetime.now().isoformat(),
            time_spent_minutes=90
        )
        
        assert progress_data.user_email == "test@example.com"
        assert progress_data.module_id == "module_01_foundations"
        assert progress_data.completion_percentage == 75.5
        assert progress_data.time_spent_minutes == 90
    
    def test_completion_percentage_validation_success(self):
        """Test successful completion percentage validation."""
        progress_data = ProgressData(
            user_email="test@example.com",
            module_id="module_01_test",
            completion_percentage=100.0,
            last_activity=datetime.now().isoformat()
        )
        
        assert progress_data.completion_percentage == 100.0
    
    def test_completion_percentage_validation_too_low(self):
        """Test completion percentage validation with value too low."""
        with pytest.raises(ValidationError) as exc_info:
            ProgressData(
                user_email="test@example.com",
                module_id="module_01_test",
                completion_percentage=-5.0,
                last_activity=datetime.now().isoformat()
            )
        
        assert "Completion percentage must be between 0 and 100" in str(exc_info.value)
    
    def test_completion_percentage_validation_too_high(self):
        """Test completion percentage validation with value too high."""
        with pytest.raises(ValidationError) as exc_info:
            ProgressData(
                user_email="test@example.com",
                module_id="module_01_test",
                completion_percentage=150.0,
                last_activity=datetime.now().isoformat()
            )
        
        assert "Completion percentage must be between 0 and 100" in str(exc_info.value)
    
    def test_completion_percentage_rounding(self):
        """Test completion percentage rounding to 2 decimal places."""
        progress_data = ProgressData(
            user_email="test@example.com",
            module_id="module_01_test",
            completion_percentage=75.999,
            last_activity=datetime.now().isoformat()
        )
        
        assert progress_data.completion_percentage == 76.0
    
    def test_module_id_validation_success(self):
        """Test successful module ID validation."""
        progress_data = ProgressData(
            user_email="test@example.com",
            module_id="module_01_foundations",
            last_activity=datetime.now().isoformat()
        )
        
        assert progress_data.module_id == "module_01_foundations"
    
    def test_module_id_validation_empty(self):
        """Test module ID validation with empty string."""
        with pytest.raises(ValidationError) as exc_info:
            ProgressData(
                user_email="test@example.com",
                module_id="   ",
                last_activity=datetime.now().isoformat()
            )
        
        assert "Module ID cannot be empty" in str(exc_info.value)
    
    def test_module_id_validation_wrong_prefix(self):
        """Test module ID validation with wrong prefix."""
        with pytest.raises(ValidationError) as exc_info:
            ProgressData(
                user_email="test@example.com",
                module_id="lesson_01_test",
                last_activity=datetime.now().isoformat()
            )
        
        assert 'Module ID must start with "module_"' in str(exc_info.value)
    
    def test_quiz_scores_validation_success(self):
        """Test successful quiz scores validation."""
        progress_data = ProgressData(
            user_email="test@example.com",
            module_id="module_01_test",
            last_activity=datetime.now().isoformat(),
            quiz_scores={"quiz1": 85.5, "quiz2": 92.0}
        )
        
        assert progress_data.quiz_scores == {"quiz1": 85.5, "quiz2": 92.0}
    
    def test_quiz_scores_validation_out_of_range(self):
        """Test quiz scores validation with out-of-range values."""
        with pytest.raises(ValidationError) as exc_info:
            ProgressData(
                user_email="test@example.com",
                module_id="module_01_test",
                last_activity=datetime.now().isoformat(),
                quiz_scores={"quiz1": 105.0}
            )
        
        assert "Quiz score for quiz1 must be between 0 and 100" in str(exc_info.value)
    
    def test_time_spent_validation_success(self):
        """Test successful time spent validation."""
        progress_data = ProgressData(
            user_email="test@example.com",
            module_id="module_01_test",
            last_activity=datetime.now().isoformat(),
            time_spent_minutes=480  # 8 hours
        )
        
        assert progress_data.time_spent_minutes == 480
    
    def test_time_spent_validation_too_long(self):
        """Test time spent validation with unreasonably long time."""
        with pytest.raises(ValidationError) as exc_info:
            ProgressData(
                user_email="test@example.com",
                module_id="module_01_test",
                last_activity=datetime.now().isoformat(),
                time_spent_minutes=20000  # More than a week
            )
        
        assert "Time spent in single module cannot exceed one week" in str(exc_info.value)


class TestModuleConfig:
    """Test suite for ModuleConfig model."""
    
    def test_valid_module_config_creation(self):
        """Test creating valid module configuration."""
        config = ModuleConfig(
            module_id="module_01_foundations",
            title="Foundations Module",
            description="Learn the foundations of Claude Code",
            estimated_time_minutes=120,
            learning_objectives=["Understand basics", "Complete exercises"],
            difficulty_level=2
        )
        
        assert config.module_id == "module_01_foundations"
        assert config.title == "Foundations Module"
        assert config.difficulty_level == 2
        assert config.is_enabled is True
    
    def test_module_id_validation_and_normalization(self):
        """Test module ID validation and lowercase normalization."""
        config = ModuleConfig(
            module_id="MODULE_01_TEST",
            title="Test Module",
            description="Test description",
            estimated_time_minutes=60,
            learning_objectives=["Test objective"],
            difficulty_level=1
        )
        
        assert config.module_id == "module_01_test"
    
    def test_module_id_validation_invalid_characters(self):
        """Test module ID validation with invalid characters."""
        with pytest.raises(ValidationError) as exc_info:
            ModuleConfig(
                module_id="module-01-test",  # Hyphens not allowed
                title="Test Module",
                description="Test description",
                estimated_time_minutes=60,
                learning_objectives=["Test objective"],
                difficulty_level=1
            )
        
        assert "Module ID can only contain letters, numbers, and underscores" in str(exc_info.value)
    
    def test_version_validation_success(self):
        """Test successful version validation."""
        config = ModuleConfig(
            module_id="module_01_test",
            title="Test Module",
            description="Test description",
            version="2.1.0",
            estimated_time_minutes=60,
            learning_objectives=["Test objective"],
            difficulty_level=1
        )
        
        assert config.version == "2.1.0"
    
    def test_version_validation_invalid_format(self):
        """Test version validation with invalid format."""
        with pytest.raises(ValidationError) as exc_info:
            ModuleConfig(
                module_id="module_01_test",
                title="Test Module",
                description="Test description",
                version="2.1",  # Missing patch version
                estimated_time_minutes=60,
                learning_objectives=["Test objective"],
                difficulty_level=1
            )
        
        assert "Version must follow semantic versioning" in str(exc_info.value)
    
    def test_learning_objectives_validation_success(self):
        """Test successful learning objectives validation."""
        objectives = [
            "Understand the basic concepts",
            "Complete practical exercises",
            "Apply knowledge in real scenarios"
        ]
        
        config = ModuleConfig(
            module_id="module_01_test",
            title="Test Module",
            description="Test description",
            estimated_time_minutes=60,
            learning_objectives=objectives,
            difficulty_level=1
        )
        
        assert config.learning_objectives == objectives
    
    def test_learning_objectives_validation_empty_list(self):
        """Test learning objectives validation with empty list."""
        with pytest.raises(ValidationError) as exc_info:
            ModuleConfig(
                module_id="module_01_test",
                title="Test Module",
                description="Test description",
                estimated_time_minutes=60,
                learning_objectives=[],
                difficulty_level=1
            )
        
        assert "At least one learning objective is required" in str(exc_info.value)
    
    def test_learning_objectives_validation_too_short(self):
        """Test learning objectives validation with too short objective."""
        with pytest.raises(ValidationError) as exc_info:
            ModuleConfig(
                module_id="module_01_test",
                title="Test Module",
                description="Test description",
                estimated_time_minutes=60,
                learning_objectives=["Short"],  # Too short
                difficulty_level=1
            )
        
        assert "Learning objectives must be at least 10 characters" in str(exc_info.value)
    
    def test_estimated_time_validation_success(self):
        """Test successful estimated time validation."""
        config = ModuleConfig(
            module_id="module_01_test",
            title="Test Module",
            description="Test description",
            estimated_time_minutes=240,  # 4 hours
            learning_objectives=["Test objective"],
            difficulty_level=1
        )
        
        assert config.estimated_time_minutes == 240
    
    def test_estimated_time_validation_too_long(self):
        """Test estimated time validation with too long duration."""
        with pytest.raises(ValidationError) as exc_info:
            ModuleConfig(
                module_id="module_01_test",
                title="Test Module",
                description="Test description",
                estimated_time_minutes=600,  # 10 hours, too long
                learning_objectives=["Test objective"],
                difficulty_level=1
            )
        
        assert "Estimated time cannot exceed 8 hours" in str(exc_info.value)


class TestErrorLogEntry:
    """Test suite for ErrorLogEntry model."""
    
    def test_valid_error_log_entry_creation(self):
        """Test creating valid error log entry."""
        entry = ErrorLogEntry(
            timestamp=datetime.now().isoformat(),
            error_type="ValueError",
            error_message="Test error message",
            context="test_function"
        )
        
        assert entry.error_type == "ValueError"
        assert entry.error_message == "Test error message"
        assert entry.context == "test_function"
        assert entry.resolved is False
    
    def test_timestamp_validation_success(self):
        """Test successful timestamp validation."""
        timestamp = datetime.now().isoformat()
        entry = ErrorLogEntry(
            timestamp=timestamp,
            error_type="Error",
            error_message="Test",
            context="test"
        )
        
        assert entry.timestamp == timestamp
    
    def test_timestamp_validation_invalid_format(self):
        """Test timestamp validation with invalid format."""
        with pytest.raises(ValidationError) as exc_info:
            ErrorLogEntry(
                timestamp="2025-13-45 25:70:99",  # Invalid timestamp
                error_type="Error",
                error_message="Test",
                context="test"
            )
        
        assert "Timestamp must be in ISO format" in str(exc_info.value)
    
    def test_optional_fields_defaults(self):
        """Test optional fields have correct defaults."""
        entry = ErrorLogEntry(
            timestamp=datetime.now().isoformat(),
            error_type="Error",
            error_message="Test",
            context="test"
        )
        
        assert entry.user_email is None
        assert entry.module_id is None
        assert entry.traceback is None
        assert entry.resolved is False
        assert entry.resolution_notes is None


class TestEnums:
    """Test suite for enum classes."""
    
    def test_experience_level_enum(self):
        """Test ExperienceLevel enum values."""
        assert ExperienceLevel.BEGINNER == "Beginner"
        assert ExperienceLevel.INTERMEDIATE == "Intermediate"
        assert ExperienceLevel.ADVANCED == "Advanced"
        assert ExperienceLevel.EXPERT == "Expert"
    
    def test_activity_status_enum(self):
        """Test ActivityStatus enum values."""
        assert ActivityStatus.NOT_STARTED == "not_started"
        assert ActivityStatus.IN_PROGRESS == "in_progress"
        assert ActivityStatus.COMPLETED == "completed"
        assert ActivityStatus.SKIPPED == "skipped"


class TestModelSerialization:
    """Test model serialization and deserialization."""
    
    def test_user_data_serialization(self):
        """Test UserData serialization to dictionary."""
        user_data = UserData(
            email="test@example.com",
            first_name="John",
            registration_date=datetime.now().isoformat()
        )
        
        data_dict = user_data.dict()
        
        assert data_dict['email'] == "test@example.com"
        assert data_dict['first_name'] == "John"
        assert data_dict['experience_level'] == "Beginner"
        assert isinstance(data_dict, dict)
    
    def test_progress_data_serialization(self):
        """Test ProgressData serialization to dictionary."""
        progress_data = ProgressData(
            user_email="test@example.com",
            module_id="module_01_test",
            last_activity=datetime.now().isoformat(),
            completion_percentage=75.0
        )
        
        data_dict = progress_data.dict()
        
        assert data_dict['user_email'] == "test@example.com"
        assert data_dict['module_id'] == "module_01_test"
        assert data_dict['completion_percentage'] == 75.0
        assert isinstance(data_dict, dict)
    
    def test_model_json_serialization(self):
        """Test model JSON serialization."""
        user_data = UserData(
            email="test@example.com",
            first_name="John",
            registration_date=datetime.now().isoformat()
        )
        
        json_string = user_data.json()
        assert isinstance(json_string, str)
        assert "test@example.com" in json_string
        assert "John" in json_string


if __name__ == "__main__":
    pytest.main([__file__])