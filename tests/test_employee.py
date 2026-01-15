"""
Unit tests for Employee class.
Tests employee creation, biography management, and beenz operations.
"""
import pytest
from src.models.employee import Employee
from src.models.office import Office
from src.models.biography import Biography

class TestEmployee:
    """Test cases for Employee class"""
    
    @pytest.fixture
    def office(self):
        """Create a test office"""
        return Office("OFF-TEST", "Test City", "TC", 1000.0, "T1")
    
    @pytest.fixture
    def employee(self, office):
        """Create a test employee"""
        return Employee(
            "USR-TEST", "testuser", "password123",
            "test@hk.com", "EMP-TEST", office
        )
    
    def test_employee_creation(self, employee, office):
        """Test that employee is created correctly"""
        assert employee.employee_id == "EMP-TEST"
        assert employee.username == "testuser"
        assert employee.email == "test@hk.com"
        assert employee.office == office
        assert employee.beenz_balance == 0
        assert len(employee.projects) == 0
    
    def test_employee_inheritance(self, employee):
        """Test that employee inherits from User correctly"""
        assert employee.get_role() == "Employee"
        assert employee.access_level == "employee"
        assert employee.is_active is True
    
    def test_employee_authentication(self, employee):
        """Test employee authentication"""
        assert employee.authenticate("password123") is True
        assert employee.authenticate("wrongpassword") is False
    
    def test_employee_biography_assignment(self, employee):
        """Test assigning biography to employee"""
        bio = Biography("BIO-TEST", "EMP-TEST")
        employee.set_biography(bio)
        
        assert employee.biography is not None
        assert employee.biography.employee_id == "EMP-TEST"
    
    def test_employee_update_biography(self, employee):
        """Test updating employee biography"""
        bio = Biography("BIO-TEST", "EMP-TEST")
        employee.set_biography(bio)
        
        employee.update_biography(
            skills=["Skill1", "Skill2"],
            experience="Test experience",
            education="Test education"
        )
        
        assert "Skill1" in employee.biography.skills
        assert "Skill2" in employee.biography.skills
        assert employee.biography.experience == "Test experience"
    
    def test_employee_update_biography_without_bio_raises_error(self, employee):
        """Test that updating biography without setting it raises error"""
        with pytest.raises(ValueError, match="Biography not initialized"):
            employee.update_biography(skills=["Test"])
    
    def test_earn_beenz(self, employee):
        """Test earning beenz"""
        initial_balance = employee.beenz_balance
        employee.earn_beenz(50, "test action")
        
        assert employee.beenz_balance == initial_balance + 50
    
    def test_earn_negative_beenz_raises_error(self, employee):
        """Test that earning negative beenz raises error"""
        with pytest.raises(ValueError, match="Cannot earn negative beenz"):
            employee.earn_beenz(-10, "test")
    
    def test_redeem_beenz_success(self, employee):
        """Test successful beenz redemption"""
        employee.earn_beenz(100, "test")
        result = employee.redeem_beenz(50)
        
        assert result is True
        assert employee.beenz_balance == 50
    
    def test_redeem_beenz_insufficient_balance(self, employee):
        """Test redeem with insufficient balance"""
        employee.earn_beenz(30, "test")
        result = employee.redeem_beenz(50)
        
        assert result is False
        assert employee.beenz_balance == 30  # Balance unchanged
    
    def test_redeem_negative_beenz_raises_error(self, employee):
        """Test that redeeming negative beenz raises error"""
        with pytest.raises(ValueError, match="Cannot redeem negative beenz"):
            employee.redeem_beenz(-10)
    
    def test_join_project(self, employee):
        """Test joining a project"""
        assert len(employee.projects) == 0
        
        employee.join_project("PRJ-001")
        assert "PRJ-001" in employee.projects
        assert len(employee.projects) == 1
        
        # Joining same project again should not duplicate
        employee.join_project("PRJ-001")
        assert len(employee.projects) == 1
    
    def test_leave_project(self, employee):
        """Test leaving a project"""
        employee.join_project("PRJ-001")
        employee.join_project("PRJ-002")
        
        employee.leave_project("PRJ-001")
        assert "PRJ-001" not in employee.projects
        assert "PRJ-002" in employee.projects
        assert len(employee.projects) == 1
    
    def test_employee_added_to_office(self, employee, office):
        """Test that employee is added to office on creation"""
        assert employee in office.employees
    
    def test_employee_str_representation(self, employee):
        """Test string representation"""
        str_repr = str(employee)
        assert "Employee" in str_repr
        assert "testuser" in str_repr
        assert "Test City" in str_repr
    
    def test_employee_has_permission(self, employee):
        """Test permission checking"""
        # Employee should have employee permission
        assert employee.has_permission("employee") is True
        
        # Employee should not have manager permission
        assert employee.has_permission("manager") is False
        
        # Employee should not have admin permission
        assert employee.has_permission("admin") is False


class TestEmployeeEdgeCases:
    """Edge case tests for Employee"""
    
    def test_multiple_projects(self):
        """Test employee can join multiple projects"""
        office = Office("OFF-TEST", "Test", "TC", 1000.0, "T1")
        emp = Employee("U1", "user", "pass", "e@t.com", "E1", office)
        
        for i in range(10):
            emp.join_project(f"PRJ-{i}")
        
        assert len(emp.projects) == 10
    
    def test_beenz_balance_never_negative(self):
        """Test beenz balance cannot go negative"""
        office = Office("OFF-TEST", "Test", "TC", 1000.0, "T1")
        emp = Employee("U1", "user", "pass", "e@t.com", "E1", office)
        
        emp.earn_beenz(50, "test")
        result = emp.redeem_beenz(100)  # Try to redeem more than balance
        
        assert result is False
        assert emp.beenz_balance >= 0