from http import HTTPStatus
from unittest import mock

from django.test import TestCase
from django.urls import reverse
from wagtail import VERSION as WAGTAIL_VERSION
from wagtail.test.utils import WagtailTestUtils


class WagtailPurgeTestCase(WagtailTestUtils, TestCase):
    @classmethod
    def setUpTestData(cls) -> None:
        cls.superuser = cls.create_test_user()

        if WAGTAIL_VERSION >= (8, 0):
            cls.user = cls.create_user(
                username="non-superuser", permissions=["access_admin"]
            )
        else:
            from django.contrib.auth.models import Permission

            cls.user = cls.create_user(username="non-superuser")
            cls.user.user_permissions.add(
                Permission.objects.get(codename="access_admin")
            )

        cls.purge_view_url = reverse("purge")
        cls.admin_url = reverse("wagtailadmin_home")

    def setUp(self) -> None:
        self.client.force_login(self.superuser)

    def test_menu_item__superuser(self):
        response = self.client.get(self.admin_url)
        self.assertContains(response, "CDN purge")
        self.assertContains(response, self.purge_view_url)

    def test_menu_item__nonsuperuser(self):
        self.client.force_login(self.user)

        response = self.client.get(self.admin_url)
        self.assertNotContains(response, "CDN purge")
        self.assertNotContains(response, self.purge_view_url)

    def test_view__superuser(self):
        response = self.client.get(self.purge_view_url)
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_view__nonsuperuser(self):
        self.client.force_login(self.user)
        response = self.client.get(self.purge_view_url)
        self.assertEqual(response.status_code, HTTPStatus.FOUND)
        self.assertEqual(
            response.context["message"],
            "Sorry, you do not have permission to access this area.",
        )

    def test_view_validates_url(self):
        response = self.client.post(self.purge_view_url, {"url": "foo"})
        self.assertContains(response, "Enter a valid URL.")
        self.assertNotContains(response, "Purge request submitted for")

    @mock.patch("wagtail_purge.views.purge_url_from_cache")
    def test_view_post_calls_purge_url_from_cache(self, mocked_purge):
        url = "https://example.com"
        response = self.client.post(self.purge_view_url, {"url": url})

        mocked_purge.assert_called_with("https://example.com")
        self.assertRedirects(response, self.purge_view_url)

        self.assertEqual(
            response.context["message"], f"Purge request submitted for {url}"
        )
