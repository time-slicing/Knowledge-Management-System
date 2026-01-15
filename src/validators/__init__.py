"""
OCL-style validators and constraints for the KMS domain model.

This package exposes small, composable functions that implement
business rules as explicit "constraints", similar to how they
would be written in Object Constraint Language (OCL).
"""

from .constraints import (
    ensure_biography_not_outdated,
    ensure_project_team_size_valid,
    ensure_attachment_size_valid,
    ensure_beenz_balance_non_negative,
    ensure_client_can_access_project,
    ensure_employee_has_office,
    ensure_email_indexed_for_search,
    check_precondition,
    check_postcondition,
)

__all__ = [
    "ensure_biography_not_outdated",
    "ensure_project_team_size_valid",
    "ensure_attachment_size_valid",
    "ensure_beenz_balance_non_negative",
    "ensure_client_can_access_project",
    "ensure_employee_has_office",
    "ensure_email_indexed_for_search",
    "check_precondition",
    "check_postcondition",
]

