"""
Main Application - Demonstrates the KMS system
H&K Knowledge Management System
"""

from src.models.office import Office
from src.models.employee import Employee
from src.models.client import Client
from src.models.manager import Manager
from src.models.biography import Biography
from src.models.project import Project
from src.models.beenz import BeenzSystem
from src.services.auth_service import AuthenticationService
from src.services.search_service import SearchService
from src.services.email_service import EmailService


def print_header(title: str):
    """Print a formatted header"""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)


def print_section(title: str):
    """Print a section header"""
    print(f"\n--- {title} ---")


def main():
    """
    Main function demonstrating the KMS system.

    This demonstrates:
    1. Object creation (OOP)
    2. Employee searching for emails (Use Case)
    3. Beenz rewards system
    4. Authentication
    5. Project management
    """

    print_header("H&K KNOWLEDGE MANAGEMENT SYSTEM - DEMONSTRATION")

    # Initialize services
    print_section("Initializing Services")
    auth_service = AuthenticationService()
    search_service = SearchService()
    email_service = EmailService()
    beenz_system = BeenzSystem()

    # Create offices
    print_section("Creating H&K Offices")
    office_toronto = Office("OFF-001", "Toronto", "CA", 1544.0, "T1")
    office_paris = Office("OFF-002", "Paris", "FR", 14.4, "Dial-up")
    office_newyork = Office("OFF-003", "New York", "US", 1544.0, "T1")

    print(f"✓ {office_toronto}")
    print(f"✓ {office_paris}")
    print(f"✓ {office_newyork}")

    # Create employees
    print_section("Creating Employees")

    # Employee 1: Andrea Bartolucci
    andrea = Employee(
        "USR-001", "abartolucci", "password123",
        "andrea@hk.com", "EMP-001", office_toronto
    )
    andrea_bio = Biography("BIO-001", "EMP-001")
    andrea_bio.update(
        skills=["Public Relations", "Marketing", "Client Relations"],
        experience="10 years in PR and marketing for technology sector",
        education="MBA in Marketing"
    )
    andrea.set_biography(andrea_bio)
    print(f"✓ {andrea}")

    # Employee 2: John Smith
    john = Employee(
        "USR-002", "jsmith", "password123",
        "john@hk.com", "EMP-002", office_newyork
    )
    john_bio = Biography("BIO-002", "EMP-002")
    john_bio.update(
        skills=["Content Strategy", "Social Media", "Crisis Management"],
        experience="5 years in digital communications",
        education="BA in Communications"
    )
    john.set_biography(john_bio)
    print(f"✓ {john}")

    # Manager: Ted Graham
    ted = Manager(
        "USR-003", "tgraham", "password123",
        "ted@hk.com", "EMP-003", office_newyork
    )
    ted_bio = Biography("BIO-003", "EMP-003")
    ted_bio.update(
        skills=["Knowledge Management", "Leadership", "Strategy"],
        experience="15 years in KM and organizational development",
        education="PhD in Information Science"
    )
    ted.set_biography(ted_bio)
    print(f"✓ {ted}")

    # Add team members to manager
    ted.add_team_member("EMP-001")
    ted.add_team_member("EMP-002")

    # Create client
    print_section("Creating Client")
    acme_client = Client(
        "USR-004", "acmecorp", "password123",
        "contact@acme.com", "CLI-001",
        "ACME Corporation", "Technology"
    )
    acme_client.set_logo("https://acme.com/logo.png")
    acme_client.set_custom_branding({"color": "blue", "theme": "modern"})
    print(f"✓ {acme_client}")

    # Create project
    print_section("Creating Project")
    project = Project("PRJ-001", "ACME Product Launch Campaign", acme_client)
    project.add_team_member(andrea)
    project.add_team_member(john)

    print(f"✓ {project}")
    print(f"  Team size: {project.get_team_size()}")
    print(f"  Validation: {project.validate_team_size()}")

    # Authentication demonstration
    print_section("User Authentication")
    session1 = auth_service.login(andrea, "password123")
    session2 = auth_service.login(john, "password123")
    session3 = auth_service.login(ted, "password123")

    # Create and archive emails
    print_section("Creating and Archiving Emails")

    email1 = email_service.create_email(
        "Product Launch Strategy Meeting",
        "Team, we need to discuss the product launch strategy for ACME. "
        "Please review the attached presentation before our meeting.",
        andrea,
        project
    )
    email_service.add_attachment_to_email(
        email1, "strategy.pdf", 2048000, "application/pdf"
    )
    email_service.send_email(email1, [john, ted])
    project.archive_email(email1)
    search_service.add_email(email1)
    beenz_system.award_beenz(andrea, "upload_email")

    email2 = email_service.create_email(
        "ACME Social Media Plan",
        "Here's the draft social media plan for the ACME product launch. "
        "It includes Facebook, Twitter, and LinkedIn strategies.",
        john,
        project
    )
    email_service.send_email(email2, [andrea])
    project.archive_email(email2)
    search_service.add_email(email2)
    beenz_system.award_beenz(john, "upload_email")

    email3 = email_service.create_email(
        "Meeting Notes: Product Features",
        "Notes from today's meeting about ACME product features and positioning.",
        andrea,
        project
    )
    project.archive_email(email3)
    search_service.add_email(email3)
    beenz_system.award_beenz(andrea, "upload_email")

    # Search use case
    print_section("USE CASE: Search Project Emails")
    print("\nScenario: Andrea needs to find emails about 'product launch'")

    if auth_service.is_authenticated(session1):
        current_user = auth_service.get_current_user(session1)
        print(f"✓ User {current_user.username} is authenticated")

        print(f"\n{current_user.username} searching for 'product launch'...")
        results = search_service.search_by_keyword("product")

        print(f"\nSearch Results ({len(results)} emails found):")
        for i, email in enumerate(results, 1):
            print(f"\n{i}. {email}")
            print(f"   From: {email.sender.username}")
            print(f"   Date: {email.sent_date.strftime('%Y-%m-%d %H:%M')}")
            print(f"   Attachments: {len(email.attachments)}")
            print(f"   Access count: {email.access_count}")

        if results:
            selected_email = results[0]
            selected_email.increment_access_count()
            beenz_system.award_beenz(andrea, "search")

    # Final header
    print_header("DEMONSTRATION COMPLETE")


if __name__ == "__main__":
    main()
