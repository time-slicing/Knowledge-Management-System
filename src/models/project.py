"""
Project class - Represents H&K client projects
Demonstrates: Composition, Association
"""
from datetime import datetime
from typing import List, Optional
from .employee import Employee
from .client import Client
from .email import Email
from .document import Document

class Project:
    """
    Represents a client project in the H&K system.
    
    Demonstrates COMPOSITION and ASSOCIATION
    """
    
    MIN_TEAM_SIZE = 1
    MAX_TEAM_SIZE = 50
    
    def __init__(self, project_id: str, project_name: str, client: Client):
        """
        Initialize a Project.
        
        Args:
            project_id: Unique identifier
            project_name: Name of the project
            client: Client who owns the project
        """
        self.__project_id = project_id
        self.__project_name = project_name
        self.__client = client  # ASSOCIATION - Project belongs to Client
        self.__team_members: List[Employee] = []  # ASSOCIATION - many employees
        self.__emails: List[Email] = []  # COMPOSITION - Project owns Emails
        self.__documents: List[Document] = []  # COMPOSITION - Project owns Documents
        self.__start_date = datetime.now()
        self.__end_date: Optional[datetime] = None
        self.__status = "Active"
        
        # Grant client access to this project
        client.grant_project_access(project_id)
    
    @property
    def project_id(self) -> str:
        return self.__project_id
    
    @property
    def project_name(self) -> str:
        return self.__project_name
    
    @property
    def client(self) -> Client:
        return self.__client
    
    @property
    def team_members(self) -> List[Employee]:
        return self.__team_members.copy()
    
    @property
    def emails(self) -> List[Email]:
        return self.__emails.copy()
    
    @property
    def documents(self) -> List[Document]:
        return self.__documents.copy()
    
    @property
    def start_date(self) -> datetime:
        return self.__start_date
    
    @property
    def status(self) -> str:
        return self.__status
    
    def add_team_member(self, employee: Employee) -> None:
        """
        Add an employee to the project team.
        
        Business Rule: Team size must be between 1 and 50
        
        Args:
            employee: Employee to add
        """
        if len(self.__team_members) >= self.MAX_TEAM_SIZE:
            raise ValueError(f"Project team cannot exceed {self.MAX_TEAM_SIZE} members")
        
        if employee not in self.__team_members:
            self.__team_members.append(employee)
            employee.join_project(self.__project_id)
            print(f"✓ {employee.username} added to project '{self.__project_name}'")
    
    def remove_team_member(self, employee: Employee) -> None:
        """
        Remove an employee from the project team.
        
        Business Rule: Team must have at least 1 member
        
        Args:
            employee: Employee to remove
        """
        if len(self.__team_members) <= self.MIN_TEAM_SIZE:
            raise ValueError(f"Project must have at least {self.MIN_TEAM_SIZE} member")
        
        if employee in self.__team_members:
            self.__team_members.remove(employee)
            employee.leave_project(self.__project_id)
            print(f"✓ {employee.username} removed from project '{self.__project_name}'")
    
    def archive_email(self, email: Email) -> None:
        """
        Archive an email to this project.
        
        Args:
            email: Email to archive
        """
        self.__emails.append(email)
        email.archive()
        email.index()  # Automatically index when archiving
        print(f"✓ Email archived to project '{self.__project_name}'")
    
    def upload_document(self, document: Document) -> None:
        """
        Upload a document to this project.
        
        Args:
            document: Document to upload
        """
        self.__documents.append(document)
        document.upload()
        print(f"✓ Document uploaded to project '{self.__project_name}'")
    
    def search_emails(self, keyword: str) -> List[Email]:
        """
        Search emails in this project by keyword.
        
        Args:
            keyword: Search keyword
            
        Returns:
            List of matching emails
        """
        results = [email for email in self.__emails if email.search_match(keyword)]
        print(f"✓ Found {len(results)} emails matching '{keyword}' in project '{self.__project_name}'")
        return results
    
    def get_team_size(self) -> int:
        """Get number of team members"""
        return len(self.__team_members)
    
    def validate_team_size(self) -> bool:
        """
        Validate that team size is within acceptable range.
        
        Business Rule: 1 <= team size <= 50
        
        Returns:
            True if valid, False otherwise
        """
        team_size = self.get_team_size()
        return self.MIN_TEAM_SIZE <= team_size <= self.MAX_TEAM_SIZE
    
    def close_project(self) -> None:
        """Close the project"""
        self.__status = "Closed"
        self.__end_date = datetime.now()
        print(f"✓ Project '{self.__project_name}' closed")
    
    def __str__(self) -> str:
        return f"Project: {self.__project_name} for {self.__client.company_name} (Team: {self.get_team_size()})"
    
    def __repr__(self) -> str:
        return f"Project(id={self.__project_id}, name={self.__project_name}, status={self.__status})"