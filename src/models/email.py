"""
Email class - Represents project emails
Demonstrates: Composition, Association
"""
from datetime import datetime
from typing import List, Optional, TYPE_CHECKING
from .attachment import Attachment

if TYPE_CHECKING:
    from .employee import Employee
    from .project import Project

class Email:
    """
    Represents an email in the KMS system.
    
    Demonstrates COMPOSITION - Email HAS-A list of Attachments
    """
    
    def __init__(self, email_id: str, subject: str, body: str, 
                 sender: 'Employee', project: Optional['Project'] = None):
        """
        Initialize an Email.
        
        Args:
            email_id: Unique identifier
            subject: Email subject
            body: Email body content
            sender: Employee who sent the email
            project: Associated project (optional)
        """
        self.__email_id = email_id
        self.__subject = subject
        self.__body = body
        self.__sender = sender
        self.__recipients: List['Employee'] = []
        self.__attachments: List[Attachment] = []  # COMPOSITION
        self.__sent_date = datetime.now()
        self.__project = project
        self.__is_indexed = False
        self.__access_count = 0
    
    @property
    def email_id(self) -> str:
        return self.__email_id
    
    @property
    def subject(self) -> str:
        return self.__subject
    
    @property
    def body(self) -> str:
        return self.__body
    
    @property
    def sender(self) -> 'Employee':
        return self.__sender
    
    @property
    def recipients(self) -> List['Employee']:
        return self.__recipients.copy()
    
    @property
    def attachments(self) -> List[Attachment]:
        return self.__attachments.copy()
    
    @property
    def sent_date(self) -> datetime:
        return self.__sent_date
    
    @property
    def project(self) -> Optional['Project']:
        return self.__project
    
    @property
    def is_indexed(self) -> bool:
        return self.__is_indexed
    
    @property
    def access_count(self) -> int:
        return self.__access_count
    
    def add_recipient(self, employee: 'Employee') -> None:
        """Add a recipient to the email"""
        if employee not in self.__recipients:
            self.__recipients.append(employee)
    
    def add_attachment(self, attachment: Attachment) -> None:
        """
        Add an attachment to the email.
        
        Args:
            attachment: Attachment to add
        """
        if not attachment.validate_size():
            # Compress if too large
            attachment.compress()
        
        self.__attachments.append(attachment)
        print(f"✓ Added attachment: {attachment.filename}")
    
    def remove_attachment(self, attachment_id: str) -> None:
        """Remove an attachment"""
        self.__attachments = [a for a in self.__attachments if a.attachment_id != attachment_id]
    
    def get_attachments(self) -> List[Attachment]:
        """Get all attachments"""
        return self.__attachments.copy()
    
    def archive(self) -> None:
        """Archive this email"""
        print(f"✓ Email '{self.__subject}' archived")
    
    def index(self) -> None:
        """
        Mark email as indexed for search.
        
        Business Rule: Emails must be indexed before they can be searched
        """
        self.__is_indexed = True
        print(f"✓ Email '{self.__subject}' indexed")
    
    def increment_access_count(self) -> None:
        """Increment the access counter (for statistics)"""
        self.__access_count += 1
    
    def search_match(self, query: str) -> bool:
        """
        Check if email matches search query.
        
        Args:
            query: Search query string
            
        Returns:
            True if email matches query, False otherwise
        """
        if not self.__is_indexed:
            return False
        
        query_lower = query.lower()
        return (query_lower in self.__subject.lower() or 
                query_lower in self.__body.lower())
    
    def __str__(self) -> str:
        attachments_str = f" ({len(self.__attachments)} attachments)" if self.__attachments else ""
        return f"Email: {self.__subject} from {self.__sender.username}{attachments_str}"
    
    def __repr__(self) -> str:
        return f"Email(id={self.__email_id}, subject={self.__subject}, sender={self.__sender.username}, attachments={len(self.__attachments)})"