"""
Beenz system - Incentive/reward system
"""
from datetime import datetime
from typing import Dict, List, TYPE_CHECKING

if TYPE_CHECKING:
    from .employee import Employee

class BeenzTransaction:
    """
    Represents a single beenz transaction.
    """
    
    def __init__(self, transaction_id: str, employee_id: str, 
                 amount: int, transaction_type: str, reason: str):
        """
        Initialize a BeenzTransaction.
        
        Args:
            transaction_id: Unique identifier
            employee_id: ID of employee
            amount: Number of beenz
            transaction_type: 'earned' or 'redeemed'
            reason: Reason for transaction
        """
        self.__transaction_id = transaction_id
        self.__employee_id = employee_id
        self.__amount = amount
        self.__type = transaction_type  # 'earned' or 'redeemed'
        self.__reason = reason
        self.__timestamp = datetime.now()
    
    @property
    def transaction_id(self) -> str:
        return self.__transaction_id
    
    @property
    def employee_id(self) -> str:
        return self.__employee_id
    
    @property
    def amount(self) -> int:
        return self.__amount
    
    @property
    def transaction_type(self) -> str:
        return self.__type
    
    @property
    def reason(self) -> str:
        return self.__reason
    
    @property
    def timestamp(self) -> datetime:
        return self.__timestamp
    
    def record(self) -> None:
        """Record the transaction"""
        print(f"✓ Transaction recorded: {self.__type} {self.__amount} beenz - {self.__reason}")
    
    def __str__(self) -> str:
        return f"{self.__type.title()}: {self.__amount} beenz - {self.__reason}"
    
    def __repr__(self) -> str:
        return f"BeenzTransaction(id={self.__transaction_id}, type={self.__type}, amount={self.__amount})"


class BeenzSystem:
    """
    Manages the beenz reward system.
    """
    
    # Reward rates for different actions
    REWARD_RATES = {
        "search": 10,
        "upload_document": 25,
        "upload_email": 15,
        "update_biography": 20,
        "document_accessed": 5,  # When someone accesses your document
    }
    
    def __init__(self):
        """Initialize BeenzSystem"""
        self.__transactions: List[BeenzTransaction] = []
        self.__transaction_counter = 0
    
    def award_beenz(self, employee: 'Employee', action: str) -> None:
        """
        Award beenz to an employee for an action.
        
        Args:
            employee: Employee to reward
            action: Action performed (must be in REWARD_RATES)
        """
        if action not in self.REWARD_RATES:
            print(f"✗ Unknown action: {action}")
            return
        
        amount = self.REWARD_RATES[action]
        employee.earn_beenz(amount, action)
        
        # Record transaction
        self.__transaction_counter += 1
        transaction = BeenzTransaction(
            f"TXN-{self.__transaction_counter:05d}",
            employee.employee_id,
            amount,
            "earned",
            action
        )
        self.__transactions.append(transaction)
        transaction.record()
    
    def redeem_beenz(self, employee: 'Employee', amount: int, item: str) -> bool:
        """
        Redeem beenz for rewards.
        
        Args:
            employee: Employee redeeming beenz
            amount: Number of beenz to redeem
            item: Item being redeemed for
            
        Returns:
            True if redemption successful, False otherwise
        """
        if employee.redeem_beenz(amount):
            # Record transaction
            self.__transaction_counter += 1
            transaction = BeenzTransaction(
                f"TXN-{self.__transaction_counter:05d}",
                employee.employee_id,
                amount,
                "redeemed",
                f"Redeemed for {item}"
            )
            self.__transactions.append(transaction)
            transaction.record()
            return True
        return False
    
    def get_employee_transactions(self, employee_id: str) -> List[BeenzTransaction]:
        """Get all transactions for an employee"""
        return [t for t in self.__transactions if t.employee_id == employee_id]
    
    def get_total_earned(self, employee_id: str) -> int:
        """Get total beenz earned by employee"""
        transactions = self.get_employee_transactions(employee_id)
        return sum(t.amount for t in transactions if t.transaction_type == "earned")
    
    def get_total_redeemed(self, employee_id: str) -> int:
        """Get total beenz redeemed by employee"""
        transactions = self.get_employee_transactions(employee_id)
        return sum(t.amount for t in transactions if t.transaction_type == "redeemed")