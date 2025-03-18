from django.test import TestCase
from django.contrib.auth.models import User
from django.utils import timezone
from unittest.mock import patch

from library.models import Author, Book, Loan, Member
from library.tasks import check_overdue_loans

# Create your tests here.
class LoanTests(TestCase):
    def setUp(self):
        """Initial setup."""
        self.user = User.objects.create_user(username='test', password='testpass')
        self.member = Member.objects.create(user=self.user)
        self.author = Author.objects.create(first_name="Testname", last_name="test_last")
        self.book = Book.objects.create(title='Test Book', author=self.author, isbn='2983984', genre='fiction', available_copies=5)
        self.loan = Loan.objects.create(book=self.book, member=self.member, due_date=timezone.now().date() - timezone.timedelta(days=1))

    @patch('library.tasks.send_mail')
    def test_check_overdue_loans(self, mock_send_mail):
        """Test check over due loans."""

        check_overdue_loans()

        self.assertEqual(mock_send_mail.call_count, 1)

    def test_extend_due_date(self):
        response = self.client.post(f'api/loans/{self.loan.id}/extend_due_date/', {'additional_days': 5}, content_type='application/json')

        self.assertEqual(response.status_code, 200)

    # def test_top_active_members(self):

    #     response = self.client.post(f'api/loans/{self.loan.id}/extend_due_date/', {'additional_days': 5}, content_type='application/json')

    #     self.assertEqual(response.status_code, 200)