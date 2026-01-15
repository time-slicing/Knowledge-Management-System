"""
Search Service - Handles email and document search
"""
from typing import List, Dict
from ..models.email import Email
from ..models.document import Document

class SearchIndex:
    """
    Search index for emails and documents.
    Implements a simple inverted index.
    """
    
    def __init__(self):
        """Initialize SearchIndex"""
        self.__index: Dict[str, List[str]] = {}  # keyword: [email_ids]
        self.__emails: Dict[str, Email] = {}  # email_id: Email object
    
    def index_email(self, email: Email) -> None:
        """
        Index an email for searching.
        
        Args:
            email: Email to index
        """
        # Store email
        self.__emails[email.email_id] = email
        
        # Mark email as indexed
        email.index()
        
        # Extract keywords from subject and body
        text = (email.subject + " " + email.body).lower()
        words = text.split()
        
        # Add to inverted index
        for word in set(words):  # Use set to avoid duplicates
            if word not in self.__index:
                self.__index[word] = []
            if email.email_id not in self.__index[word]:
                self.__index[word].append(email.email_id)
    
    def query(self, keyword: str) -> List[str]:
        """
        Query the index for a keyword.
        
        Args:
            keyword: Keyword to search for
            
        Returns:
            List of email IDs matching the keyword
        """
        keyword_lower = keyword.lower()
        return self.__index.get(keyword_lower, [])
    
    def get_email(self, email_id: str) -> Email:
        """Get email by ID"""
        return self.__emails.get(email_id)


class SearchService:
    """
    Service for searching emails and documents.
    """
    
    def __init__(self):
        """Initialize SearchService"""
        self.__index = SearchIndex()
        self.__all_emails: List[Email] = []
        self.__all_documents: List[Document] = []
    
    def add_email(self, email: Email) -> None:
        """
        Add an email to the search system.
        
        Args:
            email: Email to add
        """
        self.__all_emails.append(email)
        self.__index.index_email(email)
    
    def add_document(self, document: Document) -> None:
        """Add a document to the search system"""
        self.__all_documents.append(document)
    
    def search_by_keyword(self, keyword: str) -> List[Email]:
        """
        Search emails by keyword.
        
        Args:
            keyword: Keyword to search for
            
        Returns:
            List of matching emails
        """
        email_ids = self.__index.query(keyword)
        results = [self.__index.get_email(eid) for eid in email_ids if self.__index.get_email(eid)]
        
        print(f"✓ Search for '{keyword}': Found {len(results)} results")
        return results
    
    def search_by_project(self, project_id: str) -> List[Email]:
        """
        Search emails by project.
        
        Args:
            project_id: Project ID
            
        Returns:
            List of emails for that project
        """
        results = [e for e in self.__all_emails 
                  if e.project and e.project.project_id == project_id]
        
        print(f"✓ Search for project '{project_id}': Found {len(results)} emails")
        return results
    
    def search_by_sender(self, sender_id: str) -> List[Email]:
        """
        Search emails by sender.
        
        Args:
            sender_id: Employee ID of sender
            
        Returns:
            List of emails from that sender
        """
        results = [e for e in self.__all_emails if e.sender.employee_id == sender_id]
        
        print(f"✓ Search for sender '{sender_id}': Found {len(results)} emails")
        return results
    
    def advanced_search(self, keyword: str = None, project_id: str = None, 
                       sender_id: str = None, has_attachments: bool = None) -> List[Email]:
        """
        Advanced search with multiple filters.
        
        Args:
            keyword: Keyword to search for (optional)
            project_id: Project ID filter (optional)
            sender_id: Sender ID filter (optional)
            has_attachments: Filter by attachment presence (optional)
            
        Returns:
            List of matching emails
        """
        results = self.__all_emails.copy()
        
        # Apply keyword filter
        if keyword:
            keyword_results = self.search_by_keyword(keyword)
            results = [e for e in results if e in keyword_results]
        
        # Apply project filter
        if project_id:
            results = [e for e in results 
                      if e.project and e.project.project_id == project_id]
        
        # Apply sender filter
        if sender_id:
            results = [e for e in results if e.sender.employee_id == sender_id]
        
        # Apply attachment filter
        if has_attachments is not None:
            results = [e for e in results 
                      if (len(e.attachments) > 0) == has_attachments]
        
        print(f"✓ Advanced search: Found {len(results)} results")
        return results
    
    def rank_results(self, results: List[Email], keyword: str) -> List[Email]:
        """
        Rank search results by relevance.
        
        Args:
            results: List of emails to rank
            keyword: Search keyword
            
        Returns:
            Ranked list of emails
        """
        # Simple ranking: count keyword occurrences
        def count_occurrences(email: Email, kw: str) -> int:
            text = (email.subject + " " + email.body).lower()
            return text.count(kw.lower())
        
        ranked = sorted(results, key=lambda e: count_occurrences(e, keyword), reverse=True)
        return ranked