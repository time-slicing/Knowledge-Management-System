"""
Integration tests for the KMS system.
Tests end-to-end scenarios and use cases.
"""
import pytest
from src.models.office import Office
from src.models.employee import Employee
from src.models.client import Client
from src.models.project import Project
from src.models.biography import Biography
from src.models.beenz import BeenzSystem
from src.services.auth_service import AuthenticationService
from src.services.search_service import SearchService
from src.services.email_service import EmailService

class TestIntegration:
    """Integration tests for complete workflows"""
    
    @pytest.fixture
    def setup_system(self):
        """Set up complete system for testing"""
        # Services
        auth_service = AuthenticationService()
        search_service = SearchService()
        email_service = EmailService()
        beenz_system = BeenzSystem()
        
        # Office
        office = Office("OFF-001", "Toronto", "CA", 1544.0, "T1")
        
        # Employees
        andrea = Employee("U1", "andrea", "pass123", "andrea@hk.com", "E1", office)
        andrea_bio = Biography("B1", "E1")
        andrea_bio.update(skills=["PR", "Marketing"], experience="10 years")
        andrea.set_biography(andrea_bio)
        
        john = Employee("U2", "john", "pass123", "john@hk.com", "E2", office)
        john_bio = Biography("B2", "E2")
        john_bio.update(skills=["Social Media"], experience="5 years")
        john.set_biography(john_bio)
        
        # Client
        client = Client("U3", "acme", "pass123", "client@acme.com", "C1", "ACME Corp", "Tech")
        
        # Project
        project = Project("P1", "Product Launch", client)
        project.add_team_member(andrea)
        project.add_team_member(john)
        
        return {
            'auth': auth_service,
            'search': search_service,
            'email': email_service,
            'beenz': beenz_system,
            'andrea': andrea,
            'john': john,
            'client': client,
            'project': project,
            'office': office
        }
    
    def test_complete_email_search_workflow(self, setup_system):
        """
        Test complete use case: Employee searches for project emails
        
        Workflow:
        1. Employee logs in
        2. Creates and archives emails to project
        3. Searches for emails by keyword
        4. Views email and earns beenz
        """
        sys = setup_system
        
        # Step 1: Login
        session = sys['auth'].login(sys['andrea'], "pass123")
        assert session is not None
        assert sys['auth'].is_authenticated(session) is True
        
        # Step 2: Create emails
        email1 = sys['email'].create_email(
            "Product Launch Strategy",
            "We need to finalize the product launch strategy",
            sys['andrea'],
            sys['project']
        )
        email2 = sys['email'].create_email(
            "Social Media Campaign",
            "Draft social media campaign for product",
            sys['john'],
            sys['project']
        )
        
        # Archive emails to project
        sys['project'].archive_email(email1)
        sys['project'].archive_email(email2)
        
        # Add to search index
        sys['search'].add_email(email1)
        sys['search'].add_email(email2)
        
        # Step 3: Search for emails
        results = sys['search'].search_by_keyword("product")
        assert len(results) == 2
        assert email1 in results
        assert email2 in results
        
        # Step 4: View email and earn beenz
        email1.increment_access_count()
        sys['beenz'].award_beenz(sys['andrea'], "search")
        
        assert sys['andrea'].beenz_balance > 0
        assert email1.access_count == 1
    
    def test_employee_onboarding_workflow(self, setup_system):
        """
        Test employee onboarding: new employee reads archived emails
        
        Workflow:
        1. Create project with emails
        2. Add new employee to project
        3. New employee reads archived emails
        4. New employee gets up to speed quickly
        """
        sys = setup_system
        
        # Step 1: Create emails in project
        email1 = sys['email'].create_email(
            "Project Kickoff",
            "Initial project setup and goals",
            sys['andrea'],
            sys['project']
        )
        sys['project'].archive_email(email1)
        sys['search'].add_email(email1)  
        
        # Step 2: Add new employee to project
        new_emp = Employee("U4", "newbie", "pass123", "new@hk.com", "E3", sys['office'])
        sys['project'].add_team_member(new_emp)
        
        # Step 3: New employee searches and reads project emails
        project_emails = sys['search'].search_by_project("P1")
        assert len(project_emails) >= 1
        assert email1 in project_emails
        
        # New employee can quickly get up to speed by reading archived emails
        for email in project_emails:
            email.increment_access_count()
        
        assert email1.access_count >= 1
    
    def test_credential_package_creation_workflow(self, setup_system):
        """
        Test creating credential package for client pitch
        
        Workflow:
        1. Employee searches for relevant case studies
        2. Employee retrieves colleague biographies
        3. Employee assembles credential package
        """
        sys = setup_system
        
        # Step 1: Create case study document
        from src.models.document import Document
        case_study = Document(
            "DOC-001",
            "ACME Success Story",
            "Case study of successful ACME campaign...",
            sys['andrea'],
            sys['project']
        )
        
        # Step 2: Retrieve biographies
        andrea_bio = sys['andrea'].biography
        john_bio = sys['john'].biography
        
        assert andrea_bio is not None
        assert john_bio is not None
        assert len(andrea_bio.skills) > 0
        
        # Step 3: Assemble package (simulated)
        credential_package = {
            'case_studies': [case_study],
            'team_bios': [andrea_bio, john_bio],
            'client': sys['client']
        }
        
        assert len(credential_package['case_studies']) == 1
        assert len(credential_package['team_bios']) == 2
    
    def test_beenz_incentive_workflow(self, setup_system):
        """
        Test beenz incentive system workflow
        
        Workflow:
        1. Employee contributes content
        2. Employee earns beenz
        3. Employee redeems beenz for rewards
        """
        sys = setup_system
        
        initial_balance = sys['andrea'].beenz_balance
        
        # Step 1 & 2: Contribute and earn beenz
        sys['beenz'].award_beenz(sys['andrea'], "upload_document")
        sys['beenz'].award_beenz(sys['andrea'], "search")
        sys['beenz'].award_beenz(sys['andrea'], "update_biography")
        
        # Balance should increase
        assert sys['andrea'].beenz_balance > initial_balance
        
        # Step 3: Redeem beenz
        balance_before_redemption = sys['andrea'].beenz_balance
        result = sys['beenz'].redeem_beenz(sys['andrea'], 20, "Book")
        
        assert result is True
        assert sys['andrea'].beenz_balance == balance_before_redemption - 20
    
    def test_manager_team_management_workflow(self, setup_system):
        """
        Test manager managing team workflow
        
        Workflow:
        1. Manager assigns employees to project
        2. Manager allocates bonus pool
        3. Manager distributes bonuses based on contributions
        """
        sys = setup_system
        
        # Create manager
        from src.models.manager import Manager
        manager = Manager("U5", "manager", "pass123", "mgr@hk.com", "E5", sys['office'])
        
        # Step 1: Assign employees
        manager.add_team_member(sys['andrea'].employee_id)
        manager.add_team_member(sys['john'].employee_id)
        
        assert manager.get_team_size() == 2
        
        # Step 2: Allocate bonus
        manager.allocate_bonus(5000)
        assert manager.bonus_pool == 5000
        
        # Step 3: Distribute bonuses
        result1 = manager.distribute_bonus(sys['andrea'].employee_id, 3000)
        result2 = manager.distribute_bonus(sys['john'].employee_id, 2000)
        
        assert result1 is True
        assert result2 is True
        assert manager.bonus_pool == 0
    
    def test_client_portal_access_workflow(self, setup_system):
        """
        Test client accessing their customized portal
        
        Workflow:
        1. Client logs in
        2. Client accesses only their projects
        3. Client views project information
        """
        sys = setup_system
        
        # Step 1: Client login
        session = sys['auth'].login(sys['client'], "pass123")
        assert session is not None
        
        # Step 2: Check project access
        assert sys['client'].can_access_project("P1") is True
        
        # Client should not access other projects (if they existed)
        assert sys['client'].can_access_project("P999") is False
        
        # Step 3: View project info
        project = sys['project']
        assert project.client == sys['client']
        assert len(project.team_members) == 2


class TestErrorHandling:
    """Test error handling and edge cases"""
    
    def test_authentication_failure_handling(self):
        """Test handling of authentication failures"""
        office = Office("O1", "Office", "TC", 1000.0, "T1")
        emp = Employee("U1", "emp", "pass123", "e@t.com", "E1", office)
        
        auth = AuthenticationService()
        
        # Wrong password
        session = auth.login(emp, "wrongpass")
        assert session is None
        
        # User not authenticated
        assert auth.is_authenticated("INVALID-SESSION") is False
    
    def test_business_rule_violation_handling(self):
        """Test handling of business rule violations"""
        client = Client("U1", "client", "pass", "c@t.com", "C1", "Corp", "Tech")
        project = Project("P1", "Project", client)
        office = Office("O1", "Office", "TC", 1000.0, "T1")
        
        # Violate: Remove last team member
        emp = Employee("U2", "emp", "pass", "e@t.com", "E1", office)
        project.add_team_member(emp)
        
        with pytest.raises(ValueError):
            project.remove_team_member(emp)
        
        # Violate: Exceed team size
# Violate: Exceed team size
        for i in range(49):  # was 50
            e = Employee(f"U{i+3}", f"emp{i}", "pass", f"e{i}@t.com", f"E{i+2}", office)
            project.add_team_member(e)

        extra_emp = Employee("U99", "extra", "pass", "ex@t.com", "E99", office)
        with pytest.raises(ValueError):
            project.add_team_member(extra_emp)