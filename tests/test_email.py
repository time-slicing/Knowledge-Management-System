"""
Unit tests for Email class.
Tests email creation, attachments, indexing, and search.
"""

import pytest
from src.models.email import Email
from src.models.employee import Employee
from src.models.office import Office
from src.models.attachment import Attachment
from src.models.project import Project
from src.models.client import Client


class TestEmail:
    """Test cases for Email class"""

    @pytest.fixture
    def office(self):
        """Create test office"""
        return Office("OFF-TEST", "Test City", "TC", 1000.0, "T1")

    @pytest.fixture
    def employee(self, office):
        """Create test employee"""
        return Employee("U1", "sender", "pass", "s@t.com", "E1", office)

    @pytest.fixture
    def email(self, employee):
        """Create test email"""
        return Email(
            "EMAIL-TEST",
            "Test Subject",
            "This is the email body content for testing",
            employee
        )

    def test_email_creation(self, email, employee):
        """Test email is created correctly"""
        assert email.email_id == "EMAIL-TEST"
        assert email.subject == "Test Subject"
        assert email.body == "This is the email body content for testing"
        assert email.sender == employee
        assert email.is_indexed is False
        assert email.access_count == 0

    def test_add_recipient(self, email, office):
        """Test adding recipient to email"""
        recipient = Employee("U2", "recipient", "pass", "r@t.com", "E2", office)
        email.add_recipient(recipient)

        assert recipient in email.recipients
        assert len(email.recipients) == 1

    def test_add_multiple_recipients(self, email, office):
        """Test adding multiple recipients"""
        recipients = [
            Employee("U2", "r1", "pass", "r1@t.com", "E2", office),
            Employee("U3", "r2", "pass", "r2@t.com", "E3", office),
            Employee("U4", "r3", "pass", "r3@t.com", "E4", office),
        ]

        for recipient in recipients:
            email.add_recipient(recipient)

        assert len(email.recipients) == 3

    def test_add_attachment(self, email):
        """Test adding attachment to email"""
        attachment = Attachment("ATT-001", "test.pdf", 1024000, "application/pdf")
        email.add_attachment(attachment)

        assert attachment in email.attachments
        assert len(email.attachments) == 1

    def test_add_large_attachment_compresses(self, email):
        """Test that large attachment over 5MB is rejected"""
        with pytest.raises(ValueError, match="exceeds maximum"):
            Attachment("ATT-002", "large.pdf", 6000000, "application/pdf")

    def test_remove_attachment(self, email):
        """Test removing attachment"""
        att1 = Attachment("ATT-001", "file1.pdf", 1024000, "application/pdf")
        att2 = Attachment("ATT-002", "file2.pdf", 2048000, "application/pdf")

        email.add_attachment(att1)
        email.add_attachment(att2)

        email.remove_attachment("ATT-001")

        assert att1 not in email.attachments
        assert att2 in email.attachments
        assert len(email.attachments) == 1

    def test_index_email(self, email):
        """Test indexing email for search"""
        assert email.is_indexed is False

        email.index()

        assert email.is_indexed is True

    def test_search_match_in_subject(self, email):
        """Test search matches keyword in subject"""
        email.index()

        assert email.search_match("Test") is True
        assert email.search_match("Subject") is True
        assert email.search_match("test") is True  # Case insensitive

    def test_search_match_in_body(self, email):
        """Test search matches keyword in body"""
        email.index()

        assert email.search_match("email") is True
        assert email.search_match("body") is True
        assert email.search_match("content") is True

    def test_search_no_match(self, email):
        """Test search returns false for non-matching keyword"""
        email.index()

        assert email.search_match("nonexistent") is False
        assert email.search_match("random") is False

    def test_search_fails_if_not_indexed(self, email):
        """Test that search returns false if email not indexed"""
        assert email.search_match("Test") is False

    def test_increment_access_count(self, email):
        """Test incrementing access counter"""
        assert email.access_count == 0

        email.increment_access_count()
        assert email.access_count == 1

        email.increment_access_count()
        email.increment_access_count()
        assert email.access_count == 3

    def test_email_with_project(self, employee):
        """Test email associated with project"""
        client = Client("U2", "client", "pass", "c@t.com", "C1", "Corp", "Tech")
        project = Project("PRJ-001", "Test Project", client)

        email = Email("E1", "Subject", "Body", employee, project)

        assert email.project == project

    def test_email_str_representation(self, email):
        """Test string representation"""
        str_repr = str(email)

        assert "Email" in str_repr
        assert "Test Subject" in str_repr
        assert "sender" in str_repr


class TestEmailBusinessRules:
    """Test business rules for Email"""

    def test_email_must_be_indexed_before_search(self):
        """Business Rule: Email must be indexed before it can be searched"""
        office = Office("O1", "Office", "TC", 1000.0, "T1")
        sender = Employee("U1", "sender", "pass", "s@t.com", "E1", office)
        email = Email("E1", "Test", "Body", sender)

        assert email.is_indexed is False
        assert email.search_match("Test") is False

        email.index()

        assert email.is_indexed is True
        assert email.search_match("Test") is True
