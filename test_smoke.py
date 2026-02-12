from django.contrib.sites.models import Site
from django.test import TestCase
from django.urls import reverse


class TestProjectSmoke(TestCase):
    @classmethod
    def setUpTestData(cls):
        Site.objects.update_or_create(
            id=2,
            defaults={'domain': 'testserver', 'name': 'testserver'}
        )

    def test_home_page(self):
        response = self.client.get(reverse('blog:index'))
        self.assertEqual(response.status_code, 200)

    def test_login_page(self):
        response = self.client.get(reverse('account_login'))
        self.assertEqual(response.status_code, 200)
