"""
Employee class - Represents H&K employees
Demonstrates: Inheritance, Composition
"""
from typing import List, Optional
from datetime import datetime
from .user import User
from .biography import Biography
from .office import Office

class Employee(User):
    """
    Employee class inheriting from User.
    
    Demonstrates INHERITANCE - Employee IS-A User
    Demonstrates COMPOSITION - Employee HAS-A Biography and Office
    """
    
    def __init__(self, user_id: str, username: str, password: str, 
                 email: str, employee_id: str, office: Office):
        """
        Initialize an Employee.
        
        Args:
            user_id: User ID
            username: Username
            password: Password
            email: Email address
            employee_id: Employee-specific ID
            office: Office where employee works
        """
        # Call parent constructor (INHERITANCE)
        super().__init__(user_id, username, password, email, "employee")
        
        self.__employee_id = employee_id
        self.__office = office  # COMPOSITION - Employee HAS-A Office
        self.__biography: Optional[Biography] = None  # COMPOSITION - Employee HAS-A Biography
        self.__beenz_balance = 0
        self.__projects: List[str] = []  # List of project IDs
        self.__join_date = datetime.now()
        
        # Add employee to office
        office.add_employee(self)
    
    @property
    def employee_id(self) -> str:
        return self.__employee_id
    
    @property
    def office(self) -> Office:
        return self.__office
    
    @property
    def biography(self) -> Optional[Biography]:
        return self.__biography
    
    @property
    def beenz_balance(self) -> int:
        return self.__beenz_balance
    
    @property
    def projects(self) -> List[str]:
        return self.__projects.copy()
    
    @property
    def join_date(self) -> datetime:
        return self.__join_date
    
    def set_biography(self, biography: Biography) -> None:
        """Assign biography to employee"""
        self.__biography = biography
    
    def update_biography(self, skills: List[str] = None, 
                        experience: str = None, education: str = None) -> None:
        """
        Update employee biography.
        
        Args:
            skills: List of skills
            experience: Work experience
            education: Education background
        """
        if self.__biography is None:
            raise ValueError("Biography not initialized for this employee")
        
        self.__biography.update(skills, experience, education)
    
    def earn_beenz(self, amount: int, reason: str = "") -> None:
        """
        Award beenz to employee.
        
        Args:
            amount: Number of beenz to award
            reason: Reason for awarding beenz
        """
        if amount < 0:
            raise ValueError("Cannot earn negative beenz")
        
        self.__beenz_balance += amount
        print(f"✓ {self.username} earned {amount} beenz! Reason: {reason}")
    
    def redeem_beenz(self, amount: int) -> bool:
        """
        Redeem beenz for rewards.
        
        Args:
            amount: Number of beenz to redeem
            
        Returns:
            True if redemption successful, False otherwise
        """
        if amount < 0:
            raise ValueError("Cannot redeem negative beenz")
        
        if self.__beenz_balance >= amount:
            self.__beenz_balance -= amount
            print(f"✓ {self.username} redeemed {amount} beenz. Remaining: {self.__beenz_balance}")
            return True
        else:
            print(f"✗ Insufficient beenz. Balance: {self.__beenz_balance}, Required: {amount}")
            return False
    
    def join_project(self, project_id: str) -> None:
        """
        Assign employee to a project.
        
        Args:
            project_id: ID of project to join
        """
        if project_id not in self.__projects:
            self.__projects.append(project_id)
            print(f"✓ {self.username} joined project {project_id}")
    
    def leave_project(self, project_id: str) -> None:
        """
        Remove employee from a project.
        
        Args:
            project_id: ID of project to leave
        """
        if project_id in self.__projects:
            self.__projects.remove(project_id)
            print(f"✓ {self.username} left project {project_id}")
    
    def get_role(self) -> str:
        """
        Implementation of abstract method from User.
        
        Demonstrates POLYMORPHISM - overriding parent's abstract method
        """
        return "Employee"
    
    def __str__(self) -> str:
        return f"Employee: {self.username} at {self.__office.location} (Beenz: {self.__beenz_balance})"
    
    def __repr__(self) -> str:
        return f"Employee(id={self.__employee_id}, username={self.username}, office={self.__office.location})"