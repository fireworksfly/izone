from django.test import TestCase
from django.urls import reverse
from django.contrib.sites.models import Site


class TestArticleAdminUrl(TestCase):

    def test_edit_blog_url(self):
        change_url = reverse('admin:blog_article_change', args=[61])
        self.assertEqual('/adminx/blog/article/61/change/', change_url)


class TestSmokePages(TestCase):
    @classmethod
    def setUpTestData(cls):
        # SITE_ID=2 is required by settings and allauth.
        Site.objects.update_or_create(
            id=2,
            defaults={'domain': 'testserver', 'name': 'testserver'}
        )

    def test_home_page(self):
        response = self.client.get(reverse('blog:index'))
        self.assertEqual(response.status_code, 200)

    def test_robots_page(self):
        response = self.client.get(reverse('robots'))
        self.assertEqual(response.status_code, 200)

    def test_login_page(self):
        response = self.client.get(reverse('account_login'))
        self.assertEqual(response.status_code, 200)

    def test_sitemap_page(self):
        response = self.client.get('/sitemap.xml')
        self.assertEqual(response.status_code, 200)
