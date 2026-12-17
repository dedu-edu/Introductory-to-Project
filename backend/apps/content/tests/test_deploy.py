"""Байршуулалтын командууд (seed_initial, ensure_superuser, health)."""

import os
from io import StringIO
from unittest import mock

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase

from apps.content.models import Entry


class DeployCommandTests(TestCase):
    def test_seed_loads_once_and_keeps_admin_edits(self):
        call_command("seed_initial", stdout=StringIO())
        self.assertEqual(Entry.objects.count(), 69)
        Entry.objects.filter(anchor="list-append").update(summary="Админд зассан")
        out = StringIO()
        call_command("seed_initial", stdout=out)
        self.assertIn("алгасав", out.getvalue())
        self.assertEqual(Entry.objects.get(anchor="list-append").summary, "Админд зассан")

    def test_ensure_superuser_is_idempotent(self):
        env = {"DJANGO_SUPERUSER_USERNAME": "suvd", "DJANGO_SUPERUSER_PASSWORD": "a-long-pass-123"}
        with mock.patch.dict(os.environ, env):
            call_command("ensure_superuser", stdout=StringIO())
            call_command("ensure_superuser", stdout=StringIO())
        user = get_user_model().objects.get(username="suvd")
        self.assertTrue(user.is_superuser and user.check_password("a-long-pass-123"))

    def test_ensure_superuser_skips_without_env(self):
        with mock.patch.dict(os.environ, {"DJANGO_SUPERUSER_USERNAME": "", "DJANGO_SUPERUSER_PASSWORD": ""}):
            call_command("ensure_superuser", stdout=StringIO())
        self.assertFalse(get_user_model().objects.exists())

    def test_health(self):
        self.assertEqual(self.client.get("/api/health").json(), {"status": "ok"})
