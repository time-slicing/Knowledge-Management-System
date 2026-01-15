"""
Manager class - Specialized Employee with additional privileges
Demonstrates: Multi-level Inheritance
"""
from typing import List
from .employee import Employee
from .office import Office

class Manager(Employee):
    """
    Manager class inheriting from Employee.
    
    Demonstrates MULTI-LEVEL INHERITANCE:
    Manager IS-AN Employee IS-A User
    """
    
    def __init__(self, user_id: str, username: str, password: str, 
                 email: str, employee_id: str, office: Office):
        """
        Initialize a Manager.
        
        Args:
            user_id: User ID
            username: Username
            password: Password
            email: Email address
            employee_id: Employee ID
            office: Office location
        """
        # Call parent (Employee) constructor
        super().__init__(user_id, username, password, email, employee_id, office)
        
        # Override access level to manager
        self._User__access_level = "manager"  # Access parent's private attribute
        
        self.__team_members: List[str] = []  # List of employee IDs
        self.__bonus_pool = 0
    
    @property
    def team_members(self) -> List[str]:
        return self.__team_members.copy()
    
    @property
    def bonus_pool(self) -> int:
        return self.__bonus_pool
    
    def add_team_member(self, employee_id: str) -> None:
        """
        Add an employee to manager's team.
        
        Args:
            employee_id: ID of employee to add
        """
        if employee_id not in self.__team_members:
            self.__team_members.append(employee_id)
            print(f"✓ Manager {self.username} added employee {employee_id} to team")
    
    def remove_team_member(self, employee_id: str) -> None:
        """
        Remove an employee from manager's team.
        
        Args:
            employee_id: ID of employee to remove
        """
        if employee_id in self.__team_members:
            self.__team_members.remove(employee_id)
            print(f"✓ Manager {self.username} removed employee {employee_id} from team")
    
    def allocate_bonus(self, amount: int) -> None:
        """
        Allocate bonus pool for the team.
        
        Args:
            amount: Bonus amount to allocate
        """
        if amount < 0:
            raise ValueError("Bonus amount cannot be negative")
        
        self.__bonus_pool += amount
        print(f"✓ Manager {self.username} allocated ${amount} to bonus pool")
    
    def distribute_bonus(self, employee_id: str, amount: int) -> bool:
        """
        Distribute bonus from pool to team member.
        
        Args:
            employee_id: ID of employee to receive bonus
            amount: Bonus amount
            
        Returns:
            True if distribution successful, False otherwise
        """
        if employee_id not in self.__team_members:
            print(f"✗ Employee {employee_id} is not in team")
            return False
        
        if amount > self.__bonus_pool:
            print(f"✗ Insufficient bonus pool. Available: ${self.__bonus_pool}")
            return False
        
        self.__bonus_pool -= amount
        print(f"✓ Manager {self.username} distributed ${amount} bonus to {employee_id}")
        return True
    
    def get_team_size(self) -> int:
        """Get number of team members"""
        return len(self.__team_members)
    
    def get_role(self) -> str:
        """
        Override Employee's get_role method.
        
        Demonstrates POLYMORPHISM - method overriding
        """
        return "Manager"
    
    def __str__(self) -> str:
        return f"Manager: {self.username} at {self.office.location} (Team: {self.get_team_size()}, Beenz: {self.beenz_balance})"
    
    def __repr__(self) -> str:
        return f"Manager(id={self.employee_id}, username={self.username}, team_size={self.get_team_size()})"