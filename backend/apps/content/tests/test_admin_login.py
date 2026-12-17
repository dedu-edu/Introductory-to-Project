"""Шинэчилсэн админы нэвтрэх хуудас."""

from django.contrib.auth import get_user_model
from django.test import TestCase


class AdminLoginTests(TestCase):
    def setUp(self):
        get_user_model().objects.create_superuser("suvd", "", "a-long-pass-123")

    def test_login_page_has_video_background(self):
        html = self.client.get("/admin/login/").content.decode()
        self.assertIn("admin_login/code-bg.mp4", html)
        self.assertIn("Админ нэвтрэх", html)
        self.assertIn("csrfmiddlewaretoken", html)

    def test_wrong_password_shows_error(self):
        response = self.client.post("/admin/login/", {"username": "suvd", "password": "wrong"})
        self.assertEqual(response.status_code, 200)
        self.assertIn('class="errors"', response.content.decode())

    def test_correct_login_opens_admin(self):
        response = self.client.post("/admin/login/?next=/admin/", {"username": "suvd", "password": "a-long-pass-123", "next": "/admin/"})
        self.assertRedirects(response, "/admin/")
        self.assertContains(self.client.get("/admin/"), "Агуулгын удирдлага")
