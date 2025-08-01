"""
User management system for the Claude Code Learning Series

This module provides email-based authentication and JSON persistence for user data
and progress tracking. It handles user registration, authentication, and data
persistence without requiring external databases.
"""

import json
import shutil
from pathlib import Path
from typing import Dict, List, Optional, Any, Tuple
from datetime import datetime
import threading
from .data_models import UserData, ProgressData
from pydantic import ValidationError


class UserManager:
    """
    Email-based authentication and JSON persistence manager.
    
    This class handles all user-related operations including authentication,
    user data persistence, progress tracking, and data validation using
    JSON files for simple deployment without database dependencies.
    
    Attributes:
        data_dir: Directory path for storing user data files
        users_file: Path to users.json file
        progress_file: Path to progress.json file
        backup_dir: Directory for automated backups
        file_lock: Thread lock for safe concurrent access
    """
    
    def __init__(self, data_dir: str = "data/") -> None:
        """
        Initialize UserManager with data storage configuration.
        
        Args:
            data_dir: Directory path for storing user data files
        """
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        
        # Set up file paths
        self.users_file = self.data_dir / "users.json"
        self.progress_file = self.data_dir / "progress.json"
        self.backup_dir = self.data_dir / "backups"
        self.backup_dir.mkdir(exist_ok=True)
        
        # Create upload directories
        self.uploads_dir = self.data_dir / "uploads"
        self.uploads_dir.mkdir(exist_ok=True)
        
        # Thread lock for safe concurrent file operations
        self.file_lock = threading.Lock()
        
        # Initialize empty files if they don't exist
        self._initialize_data_files()
        
    def _initialize_data_files(self) -> None:
        """
        Initialize empty JSON data files if they don't exist.
        
        Creates empty users.json and progress.json files with proper structure
        if they don't already exist.
        """
        try:
            if not self.users_file.exists():
                self._safe_json_write(self.users_file, {})
                
            if not self.progress_file.exists():
                self._safe_json_write(self.progress_file, {})
                
        except Exception as e:
            raise RuntimeError(f"Failed to initialize data files: {str(e)}")
    
    def _safe_json_read(self, file_path: Path) -> Dict[str, Any]:
        """
        Safely read JSON file with error handling and backup recovery.
        
        Args:
            file_path: Path to JSON file to read
            
        Returns:
            Dict[str, Any]: Parsed JSON data
            
        Raises:
            RuntimeError: If file cannot be read or parsed
        """
        try:
            if not file_path.exists():
                return {}
            
            with file_path.open('r', encoding='utf-8') as f:
                content = f.read().strip()
                if not content:
                    return {}
                return json.loads(content)
                
        except json.JSONDecodeError as e:
            # Try to restore from backup
            backup_file = self.backup_dir / f"{file_path.name}.backup"
            if backup_file.exists():
                try:
                    with backup_file.open('r', encoding='utf-8') as f:
                        data = json.loads(f.read())
                    # Restore corrupted file from backup
                    self._safe_json_write(file_path, data)
                    return data
                except json.JSONDecodeError:
                    pass
            
            # If backup also fails, create empty file
            empty_data = {}
            self._safe_json_write(file_path, empty_data)
            raise RuntimeError(f"JSON file corrupted and backup failed: {file_path}. Created empty file.")
            
        except Exception as e:
            raise RuntimeError(f"Failed to read JSON file {file_path}: {str(e)}")
    
    def _safe_json_write(self, file_path: Path, data: Dict[str, Any]) -> None:
        """
        Safely write JSON file with atomic operations and backup creation.
        
        Args:
            file_path: Path to JSON file to write
            data: Data to write to file
            
        Raises:
            RuntimeError: If file cannot be written
        """
        try:
            # Create backup if file exists
            if file_path.exists():
                backup_file = self.backup_dir / f"{file_path.name}.backup"
                shutil.copy2(file_path, backup_file)
            
            # Write to temporary file first (atomic operation)
            temp_file = file_path.with_suffix('.tmp')
            with temp_file.open('w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            # Move temporary file to final location
            temp_file.replace(file_path)
            
        except Exception as e:
            # Clean up temporary file if it exists
            temp_file = file_path.with_suffix('.tmp')
            if temp_file.exists():
                temp_file.unlink()
            raise RuntimeError(f"Failed to write JSON file {file_path}: {str(e)}")
    
    def authenticate_user(self, email: str) -> Dict[str, Any]:
        """
        Authenticate user by email, create new user if doesn't exist.
        
        This method handles user authentication by checking if the email exists
        in the users database. If not found, it creates a new user record with
        default settings and current timestamp.
        
        Args:
            email: User's email address for authentication
            
        Returns:
            Dict[str, Any]: User data dictionary with authentication status
            
        Raises:
            ValueError: If email format is invalid
            RuntimeError: If user data cannot be loaded or saved
        """
        try:
            # Validate email format using Pydantic model
            UserData(
                email=email,
                first_name="",  # Will be updated after profile collection
                registration_date=datetime.now().isoformat()
            )
        except ValidationError as e:
            raise ValueError(f"Invalid email format: {str(e)}")
        
        with self.file_lock:
            try:
                users = self._safe_json_read(self.users_file)
                
                # Check if user exists
                if email in users:
                    # Update last login
                    users[email]['last_login'] = datetime.now().isoformat()
                    self._safe_json_write(self.users_file, users)
                    
                    return {
                        'authenticated': True,
                        'is_new_user': False,
                        'user_data': users[email]
                    }
                else:
                    # Create new user
                    new_user_data = UserData(
                        email=email,
                        first_name="New User",  # Placeholder until profile completion
                        registration_date=datetime.now().isoformat(),
                        last_login=datetime.now().isoformat()
                    ).dict()
                    
                    users[email] = new_user_data
                    self._safe_json_write(self.users_file, users)
                    
                    # Create user-specific upload directory
                    user_upload_dir = self.uploads_dir / email.replace('@', '_at_').replace('.', '_dot_')
                    user_upload_dir.mkdir(exist_ok=True)
                    
                    return {
                        'authenticated': True,
                        'is_new_user': True,
                        'user_data': new_user_data
                    }
                    
            except Exception as e:
                raise RuntimeError(f"User authentication failed: {str(e)}")
    
    def update_user_profile(self, email: str, profile_data: Dict[str, Any]) -> bool:
        """
        Update user profile information with validation.
        
        Args:
            email: User's email address
            profile_data: Dictionary containing profile updates
            
        Returns:
            bool: True if update successful, False otherwise
            
        Raises:
            ValueError: If profile data is invalid
            RuntimeError: If user data cannot be updated
        """
        with self.file_lock:
            try:
                users = self._safe_json_read(self.users_file)
                
                if email not in users:
                    raise ValueError(f"User {email} not found")
                
                # Merge existing data with updates
                updated_data = users[email].copy()
                updated_data.update(profile_data)
                
                # Validate updated data
                validated_user = UserData(**updated_data)
                users[email] = validated_user.dict()
                
                self._safe_json_write(self.users_file, users)
                return True
                
            except ValidationError as e:
                raise ValueError(f"Invalid profile data: {str(e)}")
            except Exception as e:
                raise RuntimeError(f"Failed to update user profile: {str(e)}")
    
    def save_user_progress(self, email: str, module_id: str, progress_data: Dict[str, Any]) -> None:
        """
        Save user progress data for a specific module.
        
        Args:
            email: User's email address
            module_id: ID of the module to save progress for
            progress_data: Progress data dictionary
            
        Raises:
            ValueError: If progress data is invalid
            RuntimeError: If progress cannot be saved
        """
        with self.file_lock:
            try:
                # Validate progress data
                progress_entry = ProgressData(
                    user_email=email,
                    module_id=module_id,
                    last_activity=datetime.now().isoformat(),
                    **progress_data
                )
                
                progress_records = self._safe_json_read(self.progress_file)
                
                # Create nested structure: progress_records[email][module_id] = data
                if email not in progress_records:
                    progress_records[email] = {}
                
                progress_records[email][module_id] = progress_entry.dict()
                
                self._safe_json_write(self.progress_file, progress_records)
                
            except ValidationError as e:
                raise ValueError(f"Invalid progress data: {str(e)}")
            except Exception as e:
                raise RuntimeError(f"Failed to save progress: {str(e)}")
    
    def load_user_progress(self, email: str, module_id: Optional[str] = None) -> Dict[str, Any]:
        """
        Load user progress data from JSON persistence.
        
        Args:
            email: User's email address
            module_id: Optional specific module ID to load, if None loads all modules
            
        Returns:
            Dict[str, Any]: User progress data
            
        Raises:
            RuntimeError: If progress data cannot be loaded
        """
        with self.file_lock:
            try:
                progress_records = self._safe_json_read(self.progress_file)
                
                if email not in progress_records:
                    return {}
                
                if module_id:
                    # Return specific module progress
                    return progress_records[email].get(module_id, {})
                else:
                    # Return all progress for user
                    return progress_records[email]
                    
            except Exception as e:
                raise RuntimeError(f"Failed to load progress: {str(e)}")
    
    def get_user_data(self, email: str) -> Optional[Dict[str, Any]]:
        """
        Get user data by email address.
        
        Args:
            email: User's email address
            
        Returns:
            Optional[Dict[str, Any]]: User data or None if not found
            
        Raises:
            RuntimeError: If user data cannot be loaded
        """
        with self.file_lock:
            try:
                users = self._safe_json_read(self.users_file)
                return users.get(email)
                
            except Exception as e:
                raise RuntimeError(f"Failed to get user data: {str(e)}")
    
    def get_all_users(self) -> List[str]:
        """
        Get list of all registered user email addresses.
        
        Returns:
            List[str]: List of user email addresses
            
        Raises:
            RuntimeError: If user data cannot be loaded
        """
        with self.file_lock:
            try:
                users = self._safe_json_read(self.users_file)
                return list(users.keys())
                
            except Exception as e:
                raise RuntimeError(f"Failed to get user list: {str(e)}")
    
    def delete_user(self, email: str) -> bool:
        """
        Delete user and all associated data.
        
        Args:
            email: User's email address to delete
            
        Returns:
            bool: True if deletion successful, False if user not found
            
        Raises:
            RuntimeError: If deletion fails
        """
        with self.file_lock:
            try:
                users = self._safe_json_read(self.users_file)
                progress_records = self._safe_json_read(self.progress_file)
                
                user_found = False
                
                # Remove from users
                if email in users:
                    del users[email]
                    self._safe_json_write(self.users_file, users)
                    user_found = True
                
                # Remove from progress
                if email in progress_records:
                    del progress_records[email]
                    self._safe_json_write(self.progress_file, progress_records)
                
                # Remove user upload directory
                user_upload_dir = self.uploads_dir / email.replace('@', '_at_').replace('.', '_dot_')
                if user_upload_dir.exists():
                    shutil.rmtree(user_upload_dir, ignore_errors=True)
                
                return user_found
                
            except Exception as e:
                raise RuntimeError(f"Failed to delete user: {str(e)}")
    
    def get_user_statistics(self) -> Dict[str, Any]:
        """
        Get platform usage statistics.
        
        Returns:
            Dict[str, Any]: Statistics including user count, activity metrics
            
        Raises:
            RuntimeError: If statistics cannot be calculated
        """
        with self.file_lock:
            try:
                users = self._safe_json_read(self.users_file)
                progress_records = self._safe_json_read(self.progress_file)
                
                total_users = len(users)
                active_users = 0
                total_time_minutes = 0
                modules_completed = 0
                
                # Calculate activity metrics
                cutoff_date = datetime.now().replace(day=1)  # Beginning of current month
                
                for email, user_data in users.items():
                    if user_data.get('last_login'):
                        try:
                            last_login = datetime.fromisoformat(user_data['last_login'].replace('Z', '+00:00'))
                            if last_login >= cutoff_date:
                                active_users += 1
                        except ValueError:
                            pass
                    
                    total_time_minutes += user_data.get('total_time_minutes', 0)
                    modules_completed += len(user_data.get('modules_completed', []))
                
                return {
                    'total_users': total_users,
                    'active_users_this_month': active_users,
                    'total_learning_time_minutes': total_time_minutes,
                    'total_modules_completed': modules_completed,
                    'average_time_per_user': total_time_minutes / max(total_users, 1),
                    'completion_rate': modules_completed / max(total_users, 1)
                }
                
            except Exception as e:
                raise RuntimeError(f"Failed to calculate statistics: {str(e)}")
    
    def backup_all_data(self) -> str:
        """
        Create comprehensive backup of all user data.
        
        Returns:
            str: Path to backup file
            
        Raises:
            RuntimeError: If backup creation fails
        """
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_file = self.backup_dir / f"full_backup_{timestamp}.json"
            
            with self.file_lock:
                users = self._safe_json_read(self.users_file)
                progress = self._safe_json_read(self.progress_file)
                
                backup_data = {
                    'backup_timestamp': datetime.now().isoformat(),
                    'users': users,
                    'progress': progress,
                    'metadata': {
                        'total_users': len(users),
                        'total_progress_records': sum(len(user_progress) for user_progress in progress.values())
                    }
                }
                
                self._safe_json_write(backup_file, backup_data)
                
            return str(backup_file)
            
        except Exception as e:
            raise RuntimeError(f"Failed to create backup: {str(e)}")
    
    def restore_from_backup(self, backup_file_path: str) -> bool:
        """
        Restore data from backup file.
        
        Args:
            backup_file_path: Path to backup file
            
        Returns:
            bool: True if restoration successful
            
        Raises:
            RuntimeError: If restoration fails
        """
        try:
            backup_path = Path(backup_file_path)
            if not backup_path.exists():
                raise FileNotFoundError(f"Backup file not found: {backup_file_path}")
            
            with backup_path.open('r', encoding='utf-8') as f:
                backup_data = json.load(f)
            
            # Validate backup structure
            if 'users' not in backup_data or 'progress' not in backup_data:
                raise ValueError("Invalid backup file format")
            
            with self.file_lock:
                # Create current backup before restore
                self.backup_all_data()
                
                # Restore data
                self._safe_json_write(self.users_file, backup_data['users'])
                self._safe_json_write(self.progress_file, backup_data['progress'])
                
            return True
            
        except Exception as e:
            raise RuntimeError(f"Failed to restore from backup: {str(e)}")