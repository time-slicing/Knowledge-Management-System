"""
Attachment class - Email/document attachments
"""
from datetime import datetime

class Attachment:
    """
    Represents a file attachment.
    
    Business Rule: Attachments must be <= 5MB
    """
    
    MAX_SIZE_MB = 5
    MAX_SIZE_BYTES = MAX_SIZE_MB * 1024 * 1024  # 5MB in bytes
    
    def __init__(self, attachment_id: str, filename: str, 
                 file_size: int, file_type: str, content: bytes = b''):
        """
        Initialize an Attachment.
        
        Args:
            attachment_id: Unique identifier
            filename: Name of the file
            file_size: Size in bytes
            file_type: MIME type (e.g., 'application/pdf')
            content: File content as bytes
        """
        self.__attachment_id = attachment_id
        self.__filename = filename
        self.__file_size = file_size
        self.__file_type = file_type
        self.__content = content
        self.__upload_date = datetime.now()
        
        # Validate size on creation
        if not self.validate_size():
            raise ValueError(f"File size {file_size} bytes exceeds maximum {self.MAX_SIZE_BYTES} bytes")
    
    @property
    def attachment_id(self) -> str:
        return self.__attachment_id
    
    @property
    def filename(self) -> str:
        return self.__filename
    
    @property
    def file_size(self) -> int:
        return self.__file_size
    
    @property
    def file_type(self) -> str:
        return self.__file_type
    
    @property
    def upload_date(self) -> datetime:
        return self.__upload_date
    
    def validate_size(self) -> bool:
        """
        Validate that file size is within limits.
        
        Business Rule: Attachments <= 5MB
        
        Returns:
            True if valid, False otherwise
        """
        return self.__file_size <= self.MAX_SIZE_BYTES
    
    def get_size_mb(self) -> float:
        """Get file size in megabytes"""
        return self.__file_size / (1024 * 1024)
    
    def compress(self) -> None:
        """
        Simulate file compression.
        In real implementation, this would use compression algorithms.
        """
        # Simulate 30% compression
        self.__file_size = int(self.__file_size * 0.7)
        print(f"✓ Compressed {self.__filename} to {self.get_size_mb():.2f} MB")
    
    def download(self) -> bytes:
        """
        Download file content.
        
        Returns:
            File content as bytes
        """
        return self.__content
    
    def __str__(self) -> str:
        return f"Attachment: {self.__filename} ({self.get_size_mb():.2f} MB)"
    
    def __repr__(self) -> str:
        return f"Attachment(id={self.__attachment_id}, file={self.__filename}, size={self.__file_size})"