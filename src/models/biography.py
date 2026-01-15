"""
Biography class - Employee biography/profile information
"""
from datetime import datetime, timedelta
from typing import List

class Biography:
    """
    Represents an employee's biography with skills and experience.
    
    Implements business rule: Biography must be updated every 6 months.
    """
    
    def __init__(self, bio_id: str, employee_id: str):
        """
        Initialize a Biography.
        
        Args:
            bio_id: Unique biography identifier
            employee_id: ID of associated employee
        """
        self.__bio_id = bio_id
        self.__employee_id = employee_id
        self.__skills: List[str] = []
        self.__experience = ""
        self.__education = ""
        self.__last_updated = datetime.now()
    
    @property
    def bio_id(self) -> str:
        return self.__bio_id
    
    @property
    def employee_id(self) -> str:
        return self.__employee_id
    
    @property
    def skills(self) -> List[str]:
        return self.__skills.copy()
    
    @property
    def experience(self) -> str:
        return self.__experience
    
    @property
    def education(self) -> str:
        return self.__education
    
    @property
    def last_updated(self) -> datetime:
        return self.__last_updated
    
    def add_skill(self, skill: str) -> None:
        """Add a skill to the biography"""
        if skill not in self.__skills:
            self.__skills.append(skill)
    
    def remove_skill(self, skill: str) -> None:
        """Remove a skill from the biography"""
        if skill in self.__skills:
            self.__skills.remove(skill)
    
    def update_experience(self, experience: str) -> None:
        """Update work experience"""
        self.__experience = experience
        self.__last_updated = datetime.now()
    
    def update_education(self, education: str) -> None:
        """Update education information"""
        self.__education = education
        self.__last_updated = datetime.now()
    
    def is_outdated(self) -> bool:
        """
        Check if biography is outdated (> 6 months since last update).
        
        Business Rule: Biography must be updated every 6 months.
        
        Returns:
            True if outdated, False otherwise
        """
        six_months_ago = datetime.now() - timedelta(days=180)
        return self.__last_updated < six_months_ago
    
    def get_days_since_update(self) -> int:
        """Get number of days since last update"""
        return (datetime.now() - self.__last_updated).days
    
    def update(self, skills: List[str] = None, experience: str = None, 
               education: str = None) -> None:
        """
        Update biography information.
        
        Args:
            skills: List of skills to set
            experience: Experience text
            education: Education text
        """
        if skills is not None:
            self.__skills = skills
        if experience is not None:
            self.__experience = experience
        if education is not None:
            self.__education = education
        
        self.__last_updated = datetime.now()
    
    def __str__(self) -> str:
        outdated = " [OUTDATED]" if self.is_outdated() else ""
        return f"Biography for {self.__employee_id}{outdated} - Skills: {', '.join(self.__skills)}"
    
    def __repr__(self) -> str:
        return f"Biography(id={self.__bio_id}, employee={self.__employee_id}, updated={self.__last_updated.date()})"