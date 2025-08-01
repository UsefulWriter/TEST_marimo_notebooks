"""
Pydantic data models for the Claude Code Learning Series

This module defines validated data models using Pydantic for type safety,
data validation, and JSON serialization throughout the learning platform.
All user data, progress tracking, and configuration data uses these models.
"""

from pydantic import BaseModel, EmailStr, validator, Field
from typing import Dict, List, Optional, Any, Union
from datetime import datetime
from enum import Enum


class ExperienceLevel(str, Enum):
    """User experience levels for personalized learning paths."""
    BEGINNER = "Beginner"
    INTERMEDIATE = "Intermediate"
    ADVANCED = "Advanced"
    EXPERT = "Expert"


class ActivityStatus(str, Enum):
    """Status values for learning activities."""
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    SKIPPED = "skipped"


class UserData(BaseModel):
    """
    Validated user data model with comprehensive validation.
    
    This model ensures all user information is properly validated before
    storage and provides type safety throughout the application.
    
    Attributes:
        email: User's email address (primary identifier)
        first_name: User's first name
        last_name: Optional last name
        registration_date: ISO format date string when user registered
        last_login: ISO format date string of last login
        preferences: Dictionary of user preferences and settings
        learning_goals: Optional text description of user's learning objectives
        experience_level: User's self-reported experience level
        total_time_minutes: Total time spent in learning modules
        modules_completed: List of completed module IDs
    """
    
    email: EmailStr = Field(..., description="User's email address (primary identifier)")
    first_name: str = Field(..., min_length=1, max_length=50, description="User's first name")
    last_name: Optional[str] = Field(None, max_length=50, description="User's last name")
    registration_date: str = Field(..., description="ISO format registration date")
    last_login: Optional[str] = Field(None, description="ISO format last login date")
    preferences: Dict[str, Any] = Field(default_factory=dict, description="User preferences and settings")
    learning_goals: Optional[str] = Field(None, max_length=500, description="User's learning objectives")
    experience_level: ExperienceLevel = Field(default=ExperienceLevel.BEGINNER, description="User's experience level")
    total_time_minutes: int = Field(default=0, ge=0, description="Total time spent learning")
    modules_completed: List[str] = Field(default_factory=list, description="List of completed module IDs")
    
    @validator('email')
    def validate_email_format(cls, v: str) -> str:
        """
        Validate email format and normalize to lowercase.
        
        Args:
            v: Email string to validate
            
        Returns:
            str: Normalized lowercase email
            
        Raises:
            ValueError: If email format is invalid
        """
        email_str = str(v).lower().strip()
        if '@' not in email_str or '.' not in email_str.split('@')[1]:
            raise ValueError('Invalid email format: must contain @ and domain')
        if len(email_str) > 254:  # RFC 5321 limit
            raise ValueError('Email address too long (max 254 characters)')
        return email_str
    
    @validator('first_name', 'last_name')
    def validate_names(cls, v: Optional[str]) -> Optional[str]:
        """
        Validate and normalize name fields.
        
        Args:
            v: Name string to validate
            
        Returns:
            Optional[str]: Normalized name or None
            
        Raises:
            ValueError: If name contains invalid characters
        """
        if v is None:
            return None
        name = v.strip()
        if not name:
            raise ValueError('Name cannot be empty or only whitespace')
        # Allow letters, spaces, hyphens, apostrophes
        allowed_chars = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ -'")
        if not all(c in allowed_chars for c in name):
            raise ValueError('Name contains invalid characters')
        return name
    
    @validator('registration_date', 'last_login')
    def validate_date_format(cls, v: Optional[str]) -> Optional[str]:
        """
        Validate ISO format date strings.
        
        Args:
            v: Date string to validate
            
        Returns:
            Optional[str]: Valid ISO date string or None
            
        Raises:
            ValueError: If date format is invalid
        """
        if v is None:
            return None
        try:
            datetime.fromisoformat(v.replace('Z', '+00:00'))
            return v
        except ValueError:
            raise ValueError('Date must be in ISO format (YYYY-MM-DDTHH:MM:SS)')
    
    @validator('total_time_minutes')
    def validate_time_minutes(cls, v: int) -> int:
        """
        Validate time spent is reasonable.
        
        Args:
            v: Time in minutes to validate
            
        Returns:
            int: Validated time in minutes
            
        Raises:
            ValueError: If time is unreasonable
        """
        if v < 0:
            raise ValueError('Time cannot be negative')
        if v > 525600:  # 365 days * 24 hours * 60 minutes
            raise ValueError('Time cannot exceed one year (525,600 minutes)')
        return v
    
    class Config:
        """Pydantic configuration for UserData model."""
        use_enum_values = True
        validate_assignment = True
        extra = "forbid"  # Prevent additional fields


class ProgressData(BaseModel):
    """
    Validated progress data model for tracking learning progress.
    
    This model tracks user progress through individual modules and activities,
    providing detailed analytics and completion tracking.
    
    Attributes:
        user_email: Email of the user this progress belongs to
        module_id: ID of the module this progress tracks
        completion_percentage: Overall completion percentage (0-100)
        last_activity: ISO format date of last activity
        activities_completed: List of completed activity IDs
        activities_in_progress: List of activities currently in progress
        time_spent_minutes: Time spent in this specific module
        current_section: Current section/page within the module
        quiz_scores: Dictionary of quiz/assessment scores
        custom_data: Module-specific progress data
    """
    
    user_email: EmailStr = Field(..., description="User's email address")
    module_id: str = Field(..., min_length=1, description="Module identifier")
    completion_percentage: float = Field(default=0.0, ge=0.0, le=100.0, description="Completion percentage (0-100)")
    last_activity: str = Field(..., description="ISO format date of last activity")
    activities_completed: List[str] = Field(default_factory=list, description="Completed activity IDs")
    activities_in_progress: List[str] = Field(default_factory=list, description="In-progress activity IDs")
    time_spent_minutes: int = Field(default=0, ge=0, description="Time spent in this module")
    current_section: Optional[str] = Field(None, description="Current section within module")
    quiz_scores: Dict[str, float] = Field(default_factory=dict, description="Quiz and assessment scores")
    custom_data: Dict[str, Any] = Field(default_factory=dict, description="Module-specific progress data")
    
    @validator('completion_percentage')
    def validate_percentage(cls, v: float) -> float:
        """
        Validate completion percentage is within valid range.
        
        Args:
            v: Percentage value to validate
            
        Returns:
            float: Validated percentage value
            
        Raises:
            ValueError: If percentage is out of range
        """
        if not 0 <= v <= 100:
            raise ValueError('Completion percentage must be between 0 and 100')
        return round(v, 2)  # Round to 2 decimal places
    
    @validator('module_id')
    def validate_module_id(cls, v: str) -> str:
        """
        Validate module ID format.
        
        Args:
            v: Module ID to validate
            
        Returns:
            str: Validated module ID
            
        Raises:
            ValueError: If module ID format is invalid
        """
        module_id = v.strip()
        if not module_id:
            raise ValueError('Module ID cannot be empty')
        # Module IDs should follow pattern: module_XX_name
        if not module_id.startswith('module_'):
            raise ValueError('Module ID must start with "module_"')
        return module_id
    
    @validator('quiz_scores')
    def validate_quiz_scores(cls, v: Dict[str, float]) -> Dict[str, float]:
        """
        Validate quiz scores are within valid range.
        
        Args:
            v: Dictionary of quiz scores to validate
            
        Returns:
            Dict[str, float]: Validated quiz scores
            
        Raises:
            ValueError: If any score is out of range
        """
        validated_scores = {}
        for quiz_id, score in v.items():
            if not 0 <= score <= 100:
                raise ValueError(f'Quiz score for {quiz_id} must be between 0 and 100')
            validated_scores[quiz_id] = round(score, 2)
        return validated_scores
    
    @validator('time_spent_minutes')
    def validate_time_spent(cls, v: int) -> int:
        """
        Validate time spent is reasonable for a single module.
        
        Args:
            v: Time in minutes to validate
            
        Returns:
            int: Validated time in minutes
            
        Raises:
            ValueError: If time is unreasonable
        """
        if v < 0:
            raise ValueError('Time spent cannot be negative')
        if v > 10080:  # 7 days * 24 hours * 60 minutes
            raise ValueError('Time spent in single module cannot exceed one week')
        return v
    
    class Config:
        """Pydantic configuration for ProgressData model."""
        validate_assignment = True
        extra = "forbid"


class ModuleConfig(BaseModel):
    """
    Configuration model for learning modules.
    
    This model defines the structure and settings for individual learning modules,
    including content configuration, UI settings, and behavior parameters.
    
    Attributes:
        module_id: Unique identifier for the module
        title: Human-readable module title
        description: Detailed module description
        version: Module version string
        estimated_time_minutes: Estimated completion time
        prerequisites: List of prerequisite module IDs
        learning_objectives: List of learning objectives
        difficulty_level: Module difficulty rating
        is_enabled: Whether module is available to users
        ui_config: UI-specific configuration settings
        content_config: Content-specific configuration
        assessment_config: Assessment and quiz configuration
    """
    
    module_id: str = Field(..., min_length=1, description="Unique module identifier")
    title: str = Field(..., min_length=1, max_length=100, description="Module title")
    description: str = Field(..., min_length=1, max_length=500, description="Module description")
    version: str = Field(default="1.0.0", description="Module version")
    estimated_time_minutes: int = Field(..., gt=0, le=480, description="Estimated completion time")
    prerequisites: List[str] = Field(default_factory=list, description="Prerequisite module IDs")
    learning_objectives: List[str] = Field(..., min_items=1, description="Learning objectives")
    difficulty_level: int = Field(..., ge=1, le=5, description="Difficulty level (1-5)")
    is_enabled: bool = Field(default=True, description="Whether module is available")
    ui_config: Dict[str, Any] = Field(default_factory=dict, description="UI configuration")
    content_config: Dict[str, Any] = Field(default_factory=dict, description="Content configuration")
    assessment_config: Dict[str, Any] = Field(default_factory=dict, description="Assessment configuration")
    
    @validator('module_id')
    def validate_module_id_format(cls, v: str) -> str:
        """
        Validate module ID follows naming convention.
        
        Args:
            v: Module ID to validate
            
        Returns:
            str: Validated module ID
            
        Raises:
            ValueError: If module ID format is invalid
        """
        module_id = v.strip().lower()
        if not module_id.startswith('module_'):
            raise ValueError('Module ID must start with "module_"')
        # Allow letters, numbers, and underscores after "module_"
        allowed_chars = set('abcdefghijklmnopqrstuvwxyz0123456789_')
        if not all(c in allowed_chars for c in module_id):
            raise ValueError('Module ID can only contain letters, numbers, and underscores')
        return module_id
    
    @validator('version')
    def validate_version_format(cls, v: str) -> str:
        """
        Validate version follows semantic versioning.
        
        Args:
            v: Version string to validate
            
        Returns:
            str: Validated version string
            
        Raises:
            ValueError: If version format is invalid
        """
        version = v.strip()
        parts = version.split('.')
        if len(parts) != 3:
            raise ValueError('Version must follow semantic versioning (X.Y.Z)')
        for part in parts:
            if not part.isdigit():
                raise ValueError('Version parts must be integers')
        return version
    
    @validator('learning_objectives')
    def validate_objectives(cls, v: List[str]) -> List[str]:
        """
        Validate learning objectives are meaningful.
        
        Args:
            v: List of learning objectives to validate
            
        Returns:
            List[str]: Validated learning objectives
            
        Raises:
            ValueError: If objectives are invalid
        """
        if not v:
            raise ValueError('At least one learning objective is required')
        validated_objectives = []
        for obj in v:
            objective = obj.strip()
            if len(objective) < 10:
                raise ValueError('Learning objectives must be at least 10 characters')
            if len(objective) > 200:
                raise ValueError('Learning objectives must be no more than 200 characters')
            validated_objectives.append(objective)
        return validated_objectives
    
    @validator('estimated_time_minutes')
    def validate_estimated_time(cls, v: int) -> int:
        """
        Validate estimated time is reasonable.
        
        Args:
            v: Estimated time in minutes
            
        Returns:
            int: Validated time in minutes
            
        Raises:
            ValueError: If time is unreasonable
        """
        if v <= 0:
            raise ValueError('Estimated time must be greater than 0')
        if v > 480:  # 8 hours maximum
            raise ValueError('Estimated time cannot exceed 8 hours (480 minutes)')
        return v
    
    class Config:
        """Pydantic configuration for ModuleConfig model."""
        validate_assignment = True
        extra = "forbid"


class ErrorLogEntry(BaseModel):
    """
    Model for error log entries with structured data.
    
    This model ensures consistent logging of errors throughout the system
    for debugging and system improvement purposes.
    
    Attributes:
        timestamp: ISO format timestamp when error occurred
        error_type: Type of error (exception class name)
        error_message: Human-readable error message
        context: Context where error occurred
        user_email: Email of user who encountered error (if applicable)
        module_id: Module where error occurred (if applicable)
        traceback: Full error traceback for debugging
        resolved: Whether error has been resolved
        resolution_notes: Notes about error resolution
    """
    
    timestamp: str = Field(..., description="ISO format error timestamp")
    error_type: str = Field(..., description="Error type/exception class")
    error_message: str = Field(..., description="Error message")
    context: str = Field(..., description="Context where error occurred")
    user_email: Optional[EmailStr] = Field(None, description="User who encountered error")
    module_id: Optional[str] = Field(None, description="Module where error occurred")
    traceback: Optional[str] = Field(None, description="Full error traceback")
    resolved: bool = Field(default=False, description="Whether error is resolved")
    resolution_notes: Optional[str] = Field(None, description="Error resolution notes")
    
    @validator('timestamp')
    def validate_timestamp(cls, v: str) -> str:
        """
        Validate timestamp is in correct ISO format.
        
        Args:
            v: Timestamp string to validate
            
        Returns:
            str: Validated timestamp string
            
        Raises:
            ValueError: If timestamp format is invalid
        """
        try:
            datetime.fromisoformat(v.replace('Z', '+00:00'))
            return v
        except ValueError:
            raise ValueError('Timestamp must be in ISO format')
    
    class Config:
        """Pydantic configuration for ErrorLogEntry model."""
        validate_assignment = True
        extra = "forbid"