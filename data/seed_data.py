"""
Seed data for testing the KMS system.
Creates sample objects for testing purposes.
"""
from datetime import datetime, timedelta
from src.models.office import Office
from src.models.employee import Employee
from src.models.client import Client
from src.models.manager import Manager
from src.models.biography import Biography
from src.models.project import Project
from src.models.email import Email
from src.models.attachment import Attachment
from src.models.document import Document
from src.models.beenz import BeenzSystem

class SeedData:
    """
    Factory class for creating test data.
    """
    
    def __init__(self):
        """Initialize seed data"""
        self.offices = {}
        self.employees = {}
        self.clients = {}
        self.managers = {}
        self.projects = {}
        self.emails = {}
        self.beenz_system = BeenzSystem()
    
    def create_offices(self):
        """Create sample offices"""
        self.offices['toronto'] = Office(
            "OFF-001", "Toronto", "CA", 1544.0, "T1"
        )
        self.offices['paris'] = Office(
            "OFF-002", "Paris", "FR", 14.4, "Dial-up"
        )
        self.offices['newyork'] = Office(
            "OFF-003", "New York", "US", 1544.0, "T1"
        )
        self.offices['london'] = Office(
            "OFF-004", "London", "UK", 1000.0, "DSL"
        )
        return self.offices
    
    def create_employees(self):
        """Create sample employees"""
        # Employee 1: Andrea
        self.employees['andrea'] = Employee(
            "USR-001", "abartolucci", "SecurePass123",
            "andrea@hk.com", "EMP-001", self.offices['toronto']
        )
        andrea_bio = Biography("BIO-001", "EMP-001")
        andrea_bio.update(
            skills=["Public Relations", "Marketing", "Client Relations"],
            experience="10 years in PR and marketing",
            education="MBA in Marketing"
        )
        self.employees['andrea'].set_biography(andrea_bio)
        
        # Employee 2: John
        self.employees['john'] = Employee(
            "USR-002", "jsmith", "SecurePass123",
            "john@hk.com", "EMP-002", self.offices['newyork']
        )
        john_bio = Biography("BIO-002", "EMP-002")
        john_bio.update(
            skills=["Content Strategy", "Social Media"],
            experience="5 years in digital communications",
            education="BA in Communications"
        )
        self.employees['john'].set_biography(john_bio)
        
        # Employee 3: Sarah
        self.employees['sarah'] = Employee(
            "USR-003", "swilson", "SecurePass123",
            "sarah@hk.com", "EMP-003", self.offices['london']
        )
        sarah_bio = Biography("BIO-003", "EMP-003")
        sarah_bio.update(
            skills=["Crisis Management", "Media Relations"],
            experience="7 years in crisis communications",
            education="MA in Communications"
        )
        self.employees['sarah'].set_biography(sarah_bio)
        
        # Employee 4: Marie (Paris office - low bandwidth)
        self.employees['marie'] = Employee(
            "USR-004", "mdupont", "SecurePass123",
            "marie@hk.com", "EMP-004", self.offices['paris']
        )
        marie_bio = Biography("BIO-004", "EMP-004")
        marie_bio.update(
            skills=["European Markets", "French PR"],
            experience="8 years in European communications",
            education="Masters in International Relations"
        )
        self.employees['marie'].set_biography(marie_bio)
        
        return self.employees
    
    def create_managers(self):
        """Create sample managers"""
        # Manager: Ted Graham (KM Director)
        self.managers['ted'] = Manager(
            "USR-010", "tgraham", "SecurePass123",
            "ted@hk.com", "EMP-010", self.offices['newyork']
        )
        ted_bio = Biography("BIO-010", "EMP-010")
        ted_bio.update(
            skills=["Knowledge Management", "Leadership", "Strategy"],
            experience="15 years in KM and organizational development",
            education="PhD in Information Science"
        )
        self.managers['ted'].set_biography(ted_bio)
        
        # Add team members
        self.managers['ted'].add_team_member("EMP-001")
        self.managers['ted'].add_team_member("EMP-002")
        self.managers['ted'].add_team_member("EMP-003")
        
        return self.managers
    
    def create_clients(self):
        """Create sample clients"""
        self.clients['acme'] = Client(
            "USR-020", "acmecorp", "ClientPass123",
            "contact@acme.com", "CLI-001",
            "ACME Corporation", "Technology"
        )
        self.clients['acme'].set_logo("https://acme.com/logo.png")
        
        self.clients['globaltech'] = Client(
            "USR-021", "globaltech", "ClientPass123",
            "info@globaltech.com", "CLI-002",
            "GlobalTech Industries", "Manufacturing"
        )
        self.clients['globaltech'].set_logo("https://globaltech.com/logo.png")
        
        return self.clients
    
    def create_projects(self):
        """Create sample projects"""
        # Project 1: ACME Product Launch
        self.projects['acme_launch'] = Project(
            "PRJ-001", "ACME Product Launch Campaign", self.clients['acme']
        )
        self.projects['acme_launch'].add_team_member(self.employees['andrea'])
        self.projects['acme_launch'].add_team_member(self.employees['john'])
        
        # Project 2: GlobalTech Crisis Management
        self.projects['globaltech_crisis'] = Project(
            "PRJ-002", "GlobalTech Crisis Management", self.clients['globaltech']
        )
        self.projects['globaltech_crisis'].add_team_member(self.employees['sarah'])
        self.projects['globaltech_crisis'].add_team_member(self.employees['marie'])
        
        return self.projects
    
    def create_emails(self):
        """Create sample emails"""
        # Email 1: Product launch strategy
        self.emails['email1'] = Email(
            "EMAIL-001",
            "Product Launch Strategy Meeting",
            "Team, we need to discuss the product launch strategy for ACME. "
            "Please review the attached presentation before our meeting. "
            "The launch date is set for next quarter.",
            self.employees['andrea'],
            self.projects['acme_launch']
        )
        
        # Add attachment
        attachment1 = Attachment(
            "ATT-001", "strategy_presentation.pdf", 
            2048000, "application/pdf"
        )
        self.emails['email1'].add_attachment(attachment1)
        self.emails['email1'].index()
        
        # Email 2: Social media plan
        self.emails['email2'] = Email(
            "EMAIL-002",
            "ACME Social Media Plan",
            "Here's the draft social media plan for the ACME product launch. "
            "It includes Facebook, Twitter, and LinkedIn strategies. "
            "Please provide feedback by end of week.",
            self.employees['john'],
            self.projects['acme_launch']
        )
        self.emails['email2'].index()
        
        # Email 3: Crisis management update
        self.emails['email3'] = Email(
            "EMAIL-003",
            "GlobalTech Crisis Update",
            "Latest update on the GlobalTech crisis situation. "
            "Media response has been prepared. Press conference scheduled for tomorrow.",
            self.employees['sarah'],
            self.projects['globaltech_crisis']
        )
        self.emails['email3'].index()
        
        # Email 4: Meeting notes
        self.emails['email4'] = Email(
            "EMAIL-004",
            "Meeting Notes: Product Features",
            "Notes from today's meeting about ACME product features and positioning. "
            "Key decisions were made regarding target audience and messaging.",
            self.employees['andrea'],
            self.projects['acme_launch']
        )
        self.emails['email4'].index()
        
        # Email 5: Budget discussion
        self.emails['email5'] = Email(
            "EMAIL-005",
            "Budget Review for Q4",
            "We need to review the budget allocation for Q4 campaigns. "
            "Current spending is within limits but we should plan for year-end.",
            self.employees['john'],
            None  # Not associated with specific project
        )
        self.emails['email5'].index()
        
        return self.emails
    
    def create_documents(self):
        """Create sample documents"""
        documents = {}
        
        documents['case_study1'] = Document(
            "DOC-001",
            "ACME Success Story",
            "Case study documenting the successful ACME product launch campaign...",
            self.employees['andrea'],
            self.projects['acme_launch']
        )
        
        documents['template1'] = Document(
            "DOC-002",
            "Crisis Communication Template",
            "Standard template for crisis communication responses...",
            self.employees['sarah'],
            None
        )
        
        return documents
    
    def create_outdated_biography(self):
        """Create an employee with outdated biography for testing"""
        old_employee = Employee(
            "USR-099", "olduser", "password123",
            "old@hk.com", "EMP-099", self.offices['toronto']
        )
        old_bio = Biography("BIO-099", "EMP-099")
        
        # Manually set last_updated to 7 months ago
        old_bio._Biography__last_updated = datetime.now() - timedelta(days=210)
        old_employee.set_biography(old_bio)
        
        return old_employee
    
    def setup_all(self):
        """
        Create all seed data at once.
        
        Returns:
            Dictionary containing all created objects
        """
        self.create_offices()
        self.create_employees()
        self.create_managers()
        self.create_clients()
        self.create_projects()
        self.create_emails()
        
        return {
            'offices': self.offices,
            'employees': self.employees,
            'managers': self.managers,
            'clients': self.clients,
            'projects': self.projects,
            'emails': self.emails,
            'beenz_system': self.beenz_system
        }


def get_test_data():
    """
    Convenience function to get all test data.
    
    Returns:
        Dictionary with all test objects
    """
    seed = SeedData()
    return seed.setup_all()