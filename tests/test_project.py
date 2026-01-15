"""
Unit tests for Project class.
Tests project creation, team management, and email/document handling.
"""
import pytest
from src.models.project import Project
from src.models.employee import Employee
from src.models.client import Client
from src.models.office import Office
from src.models.email import Email

class TestProject:
    """Test cases for Project class"""
    
    @pytest.fixture
    def office(self):
        """Create test office"""
        return Office("OFF-TEST", "Test City", "TC", 1000.0, "T1")
    
    @pytest.fixture
    def client(self):
        """Create test client"""
        return Client(
            "USR-CLI", "testclient", "password123",
            "client@test.com", "CLI-TEST",
            "Test Corporation", "Technology"
        )
    
    @pytest.fixture
    def employees(self, office):
        """Create test employees"""
        emp1 = Employee("U1", "emp1", "pass", "e1@t.com", "E1", office)
        emp2 = Employee("U2", "emp2", "pass", "e2@t.com", "E2", office)
        emp3 = Employee("U3", "emp3", "pass", "e3@t.com", "E3", office)
        return [emp1, emp2, emp3]
    
    @pytest.fixture
    def project(self, client):
        """Create test project"""
        return Project("PRJ-TEST", "Test Project", client)
    
    def test_project_creation(self, project, client):
        """Test project is created correctly"""
        assert project.project_id == "PRJ-TEST"
        assert project.project_name == "Test Project"
        assert project.client == client
        assert project.status == "Active"
        assert len(project.team_members) == 0
    
    def test_client_granted_access_on_project_creation(self, project, client):
        """Test that client is granted access to project on creation"""
        assert project.project_id in client.accessible_projects
    
    def test_add_team_member(self, project, employees):
        """Test adding team member to project"""
        project.add_team_member(employees[0])
        
        assert employees[0] in project.team_members
        assert project.get_team_size() == 1
        assert project.project_id in employees[0].projects
    
    def test_add_multiple_team_members(self, project, employees):
        """Test adding multiple team members"""
        for emp in employees:
            project.add_team_member(emp)
        
        assert len(project.team_members) == 3
        assert project.get_team_size() == 3
    
    def test_add_duplicate_team_member(self, project, employees):
        """Test adding same team member twice"""
        project.add_team_member(employees[0])
        project.add_team_member(employees[0])
        
        # Should only be added once
        assert project.get_team_size() == 1
    
    def test_remove_team_member(self, project, employees):
        """Test removing team member"""
        project.add_team_member(employees[0])
        project.add_team_member(employees[1])
        
        project.remove_team_member(employees[0])
        
        assert employees[0] not in project.team_members
        assert employees[1] in project.team_members
        assert project.get_team_size() == 1
    
    def test_remove_last_team_member_raises_error(self, project, employees):
        """Test that removing last team member raises error"""
        project.add_team_member(employees[0])
        
        with pytest.raises(ValueError, match="must have at least 1 member"):
            project.remove_team_member(employees[0])
    
    def test_max_team_size_constraint(self, project, office):
        """Test maximum team size constraint (50 members)"""
        # Add 50 team members
        for i in range(50):
            emp = Employee(f"U{i}", f"emp{i}", "pass", f"e{i}@t.com", f"E{i}", office)
            project.add_team_member(emp)
        
        assert project.get_team_size() == 50
        
        # Try to add 51st member
        emp51 = Employee("U51", "emp51", "pass", "e51@t.com", "E51", office)
        with pytest.raises(ValueError, match="cannot exceed 50 members"):
            project.add_team_member(emp51)
    
    def test_validate_team_size_valid(self, project, employees):
        """Test team size validation with valid size"""
        project.add_team_member(employees[0])
        assert project.validate_team_size() is True
    
    def test_validate_team_size_empty(self, project):
        """Test team size validation with empty team"""
        assert project.validate_team_size() is False
    
    def test_archive_email(self, project, employees):
        """Test archiving email to project"""
        project.add_team_member(employees[0])
        
        email = Email(
            "EMAIL-TEST", "Test Subject", "Test Body",
            employees[0], project
        )
        
        project.archive_email(email)
        
        assert email in project.emails
        assert email.is_indexed is True  # Should be indexed automatically
    
    def test_search_emails(self, project, employees):
        """Test searching emails in project"""
        project.add_team_member(employees[0])
        
        email1 = Email("E1", "Product Launch", "Details about product", employees[0], project)
        email2 = Email("E2", "Meeting Notes", "Notes from meeting", employees[0], project)
        email3 = Email("E3", "Product Update", "Update on product", employees[0], project)
        
        project.archive_email(email1)
        project.archive_email(email2)
        project.archive_email(email3)
        
        results = project.search_emails("product")
        
        assert len(results) == 2  # email1 and email3 contain "product"
        assert email1 in results
        assert email3 in results
        assert email2 not in results
    
    def test_close_project(self, project):
        """Test closing a project"""
        assert project.status == "Active"
        
        project.close_project()
        
        assert project.status == "Closed"
    
    def test_project_str_representation(self, project, client):
        """Test string representation"""
        str_repr = str(project)
        assert "Test Project" in str_repr
        assert client.company_name in str_repr


class TestProjectBusinessRules:
    """Test business rules for Project"""
    
    def test_minimum_team_size_business_rule(self):
        """Business Rule: Project must have at least 1 team member"""
        client = Client("U1", "client", "pass", "c@t.com", "C1", "Corp", "Tech")
        project = Project("P1", "Project", client)
        office = Office("O1", "Office", "TC", 1000.0, "T1")
        emp = Employee("U2", "emp", "pass", "e@t.com", "E1", office)
        
        # Adding first member should work
        project.add_team_member(emp)
        assert project.validate_team_size() is True
        
        # Removing last member should fail
        with pytest.raises(ValueError):
            project.remove_team_member(emp)
    
    def test_maximum_team_size_business_rule(self):
        """Business Rule: Project team cannot exceed 50 members"""
        client = Client("U1", "client", "pass", "c@t.com", "C1", "Corp", "Tech")
        project = Project("P1", "Project", client)
        office = Office("O1", "Office", "TC", 1000.0, "T1")
        
        # Add exactly 50 members
        for i in range(50):
            emp = Employee(f"U{i+2}", f"emp{i}", "pass", f"e{i}@t.com", f"E{i}", office)
            project.add_team_member(emp)
        
        # Team size should be valid
        assert project.validate_team_size() is True
        assert project.get_team_size() == 50
        
        # Adding one more should fail
        emp_extra = Employee("U99", "extra", "pass", "ex@t.com", "E99", office)
        with pytest.raises(ValueError, match="cannot exceed 50"):
            project.add_team_member(emp_extra)