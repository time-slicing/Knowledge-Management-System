"""
Base User class - Abstract class for all users in the system
Demonstrates: Abstraction, Encapsulation
"""
from abc import ABC, abstractmethod
from datetime import datetime
from typing import Optional

class User(ABC):
    """
    Abstract base class representing a user in the KMS system.
    
    This class demonstrates the OOP principle of ABSTRACTION by defining
    a common interface that all user types must implement.
    """
    
    def __init__(self, user_id: str, username: str, password: str, 
                 email: str, access_level: str):
        """
        Initialize a User object.
        
        Demonstrates ENCAPSULATION by using private attributes (name mangling)
        
        Args:
            user_id: Unique identifier for the user
            username: Username for login
            password: Password for authentication
            email: Email address
            access_level: Level of access (admin, manager, employee, client)
        """
        self.__user_id = user_id  # Private attribute (encapsulation)
        self.__username = username
        self.__password = password  # In real system, this would be hashed
        self.__email = email
        self.__access_level = access_level
        self.__created_at = datetime.now()
        self.__is_active = True
    
    # Getters (Encapsulation - controlled access to private attributes)
    @property
    def user_id(self) -> str:
        """Get user ID"""
        return self.__user_id
    
    @property
    def username(self) -> str:
        """Get username"""
        return self.__username
    
    @property
    def email(self) -> str:
        """Get email"""
        return self.__email
    
    @property
    def access_level(self) -> str:
        """Get access level"""
        return self.__access_level
    
    @property
    def created_at(self) -> datetime:
        """Get creation timestamp"""
        return self.__created_at
    
    @property
    def is_active(self) -> bool:
        """Check if user is active"""
        return self.__is_active
    
    # Setters (Encapsulation - controlled modification)
    def set_password(self, new_password: str) -> None:
        """Change password"""
        if len(new_password) < 8:
            raise ValueError("Password must be at least 8 characters")
        self.__password = new_password
    
    def deactivate(self) -> None:
        """Deactivate user account"""
        self.__is_active = False
    
    def activate(self) -> None:
        """Activate user account"""
        self.__is_active = True
    
    def authenticate(self, password: str) -> bool:
        """
        Authenticate user with password.
        
        Args:
            password: Password to verify
            
        Returns:
            True if authentication successful, False otherwise
        """
        return self.__password == password and self.__is_active
    
    def has_permission(self, required_level: str) -> bool:
        """
        Check if user has required permission level.
        
        Args:
            required_level: Required access level
            
        Returns:
            True if user has permission, False otherwise
        """
        levels = ["client", "employee", "manager", "admin"]
        user_level_index = levels.index(self.__access_level)
        required_level_index = levels.index(required_level)
        return user_level_index >= required_level_index
    
    @abstractmethod
    def get_role(self) -> str:
        """
        Abstract method - must be implemented by subclasses.
        
        Demonstrates ABSTRACTION - forces subclasses to define their role.
        """
        pass
    
    def __str__(self) -> str:
        """String representation of user"""
        return f"{self.get_role()}: {self.__username} ({self.__email})"
    
    def __repr__(self) -> str:
        """Developer-friendly representation"""
        return f"User(id={self.__user_id}, username={self.__username}, role={self.get_role()})"