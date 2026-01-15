"""
Office class - Represents H&K office locations
"""
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from .employee import Employee

class Office:
    """
    Represents an H&K office location with connectivity information.
    """
    
    def __init__(self, office_id: str, location: str, country: str, 
                 bandwidth: float, connection_type: str):
        """
        Initialize an Office.
        
        Args:
            office_id: Unique office identifier
            location: City name (e.g., "Toronto", "Paris", "New York")
            country: Country code
            bandwidth: Connection speed in kbps
            connection_type: Type of connection (e.g., "T1", "DSL")
        """
        self.__office_id = office_id
        self.__location = location
        self.__country = country
        self.__bandwidth = bandwidth  # in kbps
        self.__connection_type = connection_type
        self.__employees: List['Employee'] = []
    
    @property
    def office_id(self) -> str:
        return self.__office_id
    
    @property
    def location(self) -> str:
        return self.__location
    
    @property
    def country(self) -> str:
        return self.__country
    
    @property
    def bandwidth(self) -> float:
        return self.__bandwidth
    
    @property
    def connection_type(self) -> str:
        return self.__connection_type
    
    @property
    def employees(self) -> List['Employee']:
        """Get list of employees in this office"""
        return self.__employees.copy()  # Return copy to prevent external modification
    
    def add_employee(self, employee: 'Employee') -> None:
        """Add an employee to this office"""
        if employee not in self.__employees:
            self.__employees.append(employee)
    
    def remove_employee(self, employee: 'Employee') -> None:
        """Remove an employee from this office"""
        if employee in self.__employees:
            self.__employees.remove(employee)
    
    def is_high_speed(self) -> bool:
        """
        Check if office has high-speed connection.
        
        Returns:
            True if bandwidth >= 1000 kbps (T1 or better)
        """
        return self.__bandwidth >= 1000.0
    
    def get_employee_count(self) -> int:
        """Get number of employees in this office"""
        return len(self.__employees)
    
    def __str__(self) -> str:
        return f"Office: {self.__location}, {self.__country} ({self.__bandwidth} kbps)"
    
    def __repr__(self) -> str:
        return f"Office(id={self.__office_id}, location={self.__location}, bandwidth={self.__bandwidth})"