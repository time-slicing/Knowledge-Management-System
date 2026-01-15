"""
Document class - Represents knowledge documents
"""
from datetime import datetime
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from .employee import Employee
    from .project import Project

class Document:
    """
    Represents a document in the knowledge management system.
    """
    
    def __init__(self, document_id: str, title: str, content: str, 
                 author: 'Employee', project: Optional['Project'] = None):
        """
        Initialize a Document.
        
        Args:
            document_id: Unique identifier
            title: Document title
            content: Document content
            author: Employee who created the document
            project: Associated project (optional)
        """
        self.__document_id = document_id
        self.__title = title
        self.__content = content
        self.__author = author
        self.__project = project
        self.__upload_date = datetime.now()
        self.__access_count = 0
        self.__folder_id: Optional[str] = None
    
    @property
    def document_id(self) -> str:
        return self.__document_id
    
    @property
    def title(self) -> str:
        return self.__title
    
    @property
    def content(self) -> str:
        return self.__content
    
    @property
    def author(self) -> 'Employee':
        return self.__author
    
    @property
    def project(self) -> Optional['Project']:
        return self.__project
    
    @property
    def upload_date(self) -> datetime:
        return self.__upload_date
    
    @property
    def access_count(self) -> int:
        return self.__access_count
    
    @property
    def folder_id(self) -> Optional[str]:
        return self.__folder_id
    
    def set_folder(self, folder_id: str) -> None:
        """Assign document to a folder"""
        self.__folder_id = folder_id
    
    def update_content(self, new_content: str) -> None:
        """Update document content"""
        self.__content = new_content
    
    def increment_access_count(self) -> None:
        """Increment access counter"""
        self.__access_count += 1
    
    def upload(self) -> None:
        """Simulate document upload"""
        print(f"✓ Document '{self.__title}' uploaded by {self.__author.username}")
    
    def download(self) -> str:
        """
        Download document content.
        
        Returns:
            Document content as string
        """
        self.increment_access_count()
        return self.__content
    
    def share(self) -> None:
        """Share document with team"""
        print(f"✓ Document '{self.__title}' shared")
    
    def __str__(self) -> str:
        return f"Document: {self.__title} by {self.__author.username}"
    
    def __repr__(self) -> str:
        return f"Document(id={self.__document_id}, title={self.__title})"