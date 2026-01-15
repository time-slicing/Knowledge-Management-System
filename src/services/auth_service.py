"""
Authentication Service - Handles user authentication
"""
from typing import Optional
from ..models.user import User

class AuthenticationService:
    """
    Service for user authentication and authorization.
    """
    
    def __init__(self):
        """Initialize AuthenticationService"""
        self.__logged_in_users: dict = {}  # session_id: User
        self.__session_counter = 0
    
    def login(self, user: User, password: str) -> Optional[str]:
        """
        Authenticate a user and create a session.
        
        Args:
            user: User attempting to log in
            password: Password to verify
            
        Returns:
            Session ID if successful, None otherwise
        """
        if user.authenticate(password):
            self.__session_counter += 1
            session_id = f"SESSION-{self.__session_counter:05d}"
            self.__logged_in_users[session_id] = user
            print(f"✓ User {user.username} logged in successfully (Session: {session_id})")
            return session_id
        else:
            print(f"✗ Authentication failed for {user.username}")
            return None
    
    def logout(self, session_id: str) -> bool:
        """
        Log out a user by session ID.
        
        Args:
            session_id: Session ID to logout
            
        Returns:
            True if logout successful, False otherwise
        """
        if session_id in self.__logged_in_users:
            user = self.__logged_in_users[session_id]
            del self.__logged_in_users[session_id]
            print(f"✓ User {user.username} logged out")
            return True
        return False
    
    def get_current_user(self, session_id: str) -> Optional[User]:
        """
        Get the currently logged-in user for a session.
        
        Args:
            session_id: Session ID
            
        Returns:
            User object if session valid, None otherwise
        """
        return self.__logged_in_users.get(session_id)
    
    def is_authenticated(self, session_id: str) -> bool:
        """
        Check if a session is authenticated.
        
        Args:
            session_id: Session ID to check
            
        Returns:
            True if authenticated, False otherwise
        """
        return session_id in self.__logged_in_users
    
    def check_permission(self, session_id: str, required_level: str) -> bool:
        """
        Check if user has required permission level.
        
        Args:
            session_id: Session ID
            required_level: Required access level
            
        Returns:
            True if user has permission, False otherwise
        """
        user = self.get_current_user(session_id)
        if user is None:
            return False
        return user.has_permission(required_level)