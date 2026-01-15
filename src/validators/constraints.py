"""
Domain constraints and validators (OCL-style) for the KMS system.

Each function here represents a *business rule* written in a
Pythonic equivalent of Object Constraint Language (OCL). They
can be called from services, models, or tests to assert that
invariants, preconditions, and postconditions hold.
"""

from typing import Callable

from ..models.biography import Biography
from ..models.project import Project
from ..models.attachment import Attachment
from ..models.employee import Employee
from ..models.client import Client
from ..models.email import Email


# ---------------------------------------------------------------------------
# Generic pre/postcondition helpers
# ---------------------------------------------------------------------------

def check_precondition(condition: bool, message: str) -> None:
    """
    Check a precondition before executing an operation.

    Raises:
        ValueError: if the condition is False.
    """
    if not condition:
        raise ValueError(f"Precondition failed: {message}")


def check_postcondition(condition: bool, message: str) -> None:
    """
    Check a postcondition after executing an operation.

    Raises:
        ValueError: if the condition is False.
    """
    if not condition:
        raise ValueError(f"Postcondition failed: {message}")


# ---------------------------------------------------------------------------
# Biography outdated constraint (6 months)
# ---------------------------------------------------------------------------

def ensure_biography_not_outdated(biography: Biography) -> None:
    """
    Business Rule:
        A Biography must be updated at least once every 6 months.

    OCL-style idea:
        context Biography
        inv NotOutdated:
            self.is_outdated() = false
    """
    if biography.is_outdated():
        raise ValueError("Biography is outdated (last update > 6 months ago).")


# ---------------------------------------------------------------------------
# Project team size (1–50 members)
# ---------------------------------------------------------------------------

def ensure_project_team_size_valid(project: Project) -> None:
    """
    Business Rule:
        1 <= project.team_members.size() <= 50

    OCL-style idea:
        context Project
        inv TeamSize:
            self.team_members->size() >= 1 and
            self.team_members->size() <= 50
    """
    if not project.validate_team_size():
        raise ValueError("Project team size must be between 1 and 50 members.")


# ---------------------------------------------------------------------------
# Attachment size limit (5MB)
# ---------------------------------------------------------------------------

def ensure_attachment_size_valid(attachment: Attachment) -> None:
    """
    Business Rule:
        attachment.file_size <= 5MB

    OCL-style idea:
        context Attachment
        inv SizeLimit:
            self.file_size <= MAX_SIZE_BYTES
    """
    if not attachment.validate_size():
        raise ValueError(
            f"Attachment '{attachment.filename}' exceeds maximum size limit of "
            f"{Attachment.MAX_SIZE_MB} MB."
        )


# ---------------------------------------------------------------------------
# Beenz balance non-negative
# ---------------------------------------------------------------------------

def ensure_beenz_balance_non_negative(employee: Employee) -> None:
    """
    Business Rule:
        employee.beenz_balance >= 0

    OCL-style idea:
        context Employee
        inv NonNegativeBeenz:
            self.beenz_balance >= 0
    """
    if employee.beenz_balance < 0:
        raise ValueError("Beenz balance must not be negative.")


# ---------------------------------------------------------------------------
# Client project access restrictions
# ---------------------------------------------------------------------------

def ensure_client_can_access_project(client: Client, project_id: str) -> None:
    """
    Business Rule:
        A Client can only access Projects they have been granted access to.

    OCL-style idea:
        context Client
        inv ProjectAccess:
            self.can_access_project(project_id) = true
    """
    if not client.can_access_project(project_id):
        raise ValueError(
            f"Client '{client.company_name}' is not allowed to access project '{project_id}'."
        )


# ---------------------------------------------------------------------------
# Employee must belong to office
# ---------------------------------------------------------------------------

def ensure_employee_has_office(employee: Employee) -> None:
    """
    Business Rule:
        Every Employee must belong to an Office.

    OCL-style idea:
        context Employee
        inv HasOffice:
            self.office <> null
    """
    if employee.office is None:
        raise ValueError(f"Employee '{employee.username}' must be assigned to an office.")


# ---------------------------------------------------------------------------
# Email indexing before search
# ---------------------------------------------------------------------------

def ensure_email_indexed_for_search(email: Email) -> None:
    """
    Business Rule:
        Email must be indexed before it can be searched.

    OCL-style idea:
        context Email
        pre SearchAllowed:
            self.is_indexed = true
    """
    if not email.is_indexed:
        raise ValueError(
            f"Email '{email.subject}' must be indexed before it can be searched."
        )


