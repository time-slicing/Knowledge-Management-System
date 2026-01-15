"""
Client class - Represents client company users
Demonstrates: Inheritance
"""
from typing import List
from .user import User

class Client(User):
    """
    Client class inheriting from User.
    
    Demonstrates INHERITANCE - Client IS-A User
    """
    
    def __init__(self, user_id: str, username: str, password: str, 
                 email: str, client_id: str, company_name: str, industry: str):
        """
        Initialize a Client.
        
        Args:
            user_id: User ID
            username: Username
            password: Password
            email: Email address
            client_id: Client-specific ID
            company_name: Name of client company
            industry: Industry sector
        """
        # Call parent constructor (INHERITANCE)
        super().__init__(user_id, username, password, email, "client")
        
        self.__client_id = client_id
        self.__company_name = company_name
        self.__industry = industry
        self.__logo_url = ""
        self.__custom_branding = {}
        self.__accessible_projects: List[str] = []  # Project IDs client can access
    
    @property
    def client_id(self) -> str:
        return self.__client_id
    
    @property
    def company_name(self) -> str:
        return self.__company_name
    
    @property
    def industry(self) -> str:
        return self.__industry
    
    @property
    def logo_url(self) -> str:
        return self.__logo_url
    
    @property
    def accessible_projects(self) -> List[str]:
        return self.__accessible_projects.copy()
    
    def set_logo(self, logo_url: str) -> None:
        """Set company logo URL"""
        self.__logo_url = logo_url
    
    def set_custom_branding(self, branding: dict) -> None:
        """
        Set custom branding for client portal.
        
        Args:
            branding: Dictionary containing branding settings
        """
        self.__custom_branding = branding
    
    def get_custom_branding(self) -> dict:
        """Get custom branding settings"""
        return self.__custom_branding.copy()
    
    def grant_project_access(self, project_id: str) -> None:
        """
        Grant access to a project.
        
        Args:
            project_id: ID of project to grant access to
        """
        if project_id not in self.__accessible_projects:
            self.__accessible_projects.append(project_id)
    
    def revoke_project_access(self, project_id: str) -> None:
        """
        Revoke access to a project.
        
        Args:
            project_id: ID of project to revoke access from
        """
        if project_id in self.__accessible_projects:
            self.__accessible_projects.remove(project_id)
    
    def can_access_project(self, project_id: str) -> bool:
        """
        Check if client can access a specific project.
        
        Args:
            project_id: Project ID to check
            
        Returns:
            True if client can access, False otherwise
        """
        return project_id in self.__accessible_projects
    
    def get_role(self) -> str:
        """
        Implementation of abstract method from User.
        
        Demonstrates POLYMORPHISM - overriding parent's abstract method
        """
        return "Client"
    
    def __str__(self) -> str:
        return f"Client: {self.__company_name} ({self.username})"
    
    def __repr__(self) -> str:
        return f"Client(id={self.__client_id}, company={self.__company_name}, industry={self.__industry})"