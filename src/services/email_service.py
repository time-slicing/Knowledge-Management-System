"""
Email Service - Handles email operations
"""
from typing import List
from ..models.email import Email
from ..models.employee import Employee
from ..models.project import Project
from ..models.attachment import Attachment

class EmailService:
    """
    Service for managing emails.
    """
    
    def __init__(self):
        """Initialize EmailService"""
        self.__emails: List[Email] = []
        self.__email_counter = 0
    
    def create_email(self, subject: str, body: str, sender: Employee, 
                    project: Project = None) -> Email:
        """
        Create a new email.
        
        Args:
            subject: Email subject
            body: Email body
            sender: Employee sending the email
            project: Associated project (optional)
            
        Returns:
            Created Email object
        """
        self.__email_counter += 1
        email_id = f"EMAIL-{self.__email_counter:05d}"
        
        email = Email(email_id, subject, body, sender, project)
        self.__emails.append(email)
        
        print(f"✓ Email created: '{subject}' by {sender.username}")
        return email
    
    def send_email(self, email: Email, recipients: List[Employee]) -> None:
        """
        Send an email to recipients.
        
        Args:
            email: Email to send
            recipients: List of recipient employees
        """
        for recipient in recipients:
            email.add_recipient(recipient)
        
        print(f"✓ Email '{email.subject}' sent to {len(recipients)} recipients")
    
    def archive_to_project(self, email: Email, project: Project) -> None:
        """
        Archive an email to a project.
        
        Args:
            email: Email to archive
            project: Project to archive to
        """
        project.archive_email(email)
    
    def add_attachment_to_email(self, email: Email, filename: str, 
                                file_size: int, file_type: str) -> Attachment:
        """
        Add an attachment to an email.
        
        Args:
            email: Email to add attachment to
            filename: Name of file
            file_size: Size in bytes
            file_type: MIME type
            
        Returns:
            Created Attachment object
        """
        attachment_id = f"ATT-{len(email.attachments) + 1:03d}"
        attachment = Attachment(attachment_id, filename, file_size, file_type)
        email.add_attachment(attachment)
        
        return attachment
    
    def get_all_emails(self) -> List[Email]:
        """Get all emails"""
        return self.__emails.copy()
    
    def get_email_by_id(self, email_id: str) -> Email:
        """Get email by ID"""
        for email in self.__emails:
            if email.email_id == email_id:
                return email
        return None