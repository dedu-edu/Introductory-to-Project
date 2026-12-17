"""Байршуулалтын командууд (seed_initial, upgrade_content, ensure_superuser, health)."""

import os
from io import StringIO
from unittest import mock

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase

from apps.content.models import Entry, Page, Section
from apps.feedback.models import Report
from apps.glossary.models import Term


class DeployCommandTests(TestCase):
    def test_seed_loads_once_and_keeps_admin_edits(self):
        call_command("seed_initial", stdout=StringIO())
        self.assertEqual(Entry.objects.count(), 135)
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


class UpgradeContentTests(TestCase):
    def make_legacy_content(self):
        """v4-ийн бүтэц: "builtins" бүлэг, админд зассан агуулга, хэрэглэгчийн мэдэгдэл."""
        builtins = Section.objects.create(slug="builtins", title="Built-in төрлүүд", order=2)
        page = Page.objects.create(section=builtins, slug="list", title="list — хуучин")
        Entry.objects.create(page=page, anchor="list-append", name="append()", summary="x",
                             signature="list.append(x)", description_md="x")
        Term.objects.create(term_en="old", term_mn="хуучин", definition_mn="x").pages.add(page)
        Report.objects.create(page_path="builtins/list", message="Хуучин мэдэгдэл")

    def test_replaces_legacy_content_once(self):
        self.make_legacy_content()
        call_command("upgrade_content", stdout=StringIO())
        self.assertFalse(Section.objects.filter(slug="builtins").exists())
        self.assertEqual(Section.objects.filter(slug="numbers").count(), 1)
        self.assertEqual(Entry.objects.count(), 135)
        self.assertEqual(Page.objects.get(slug="list").section.slug, "lists")
        self.assertFalse(Term.objects.filter(term_en="old").exists())
        self.assertEqual(Report.objects.count(), 1)  # мэдэгдэл хэвээр

        Entry.objects.filter(anchor="list-append").update(summary="Админд зассан")
        out = StringIO()
        call_command("upgrade_content", stdout=out)
        self.assertIn("алгасав", out.getvalue())
        self.assertEqual(Entry.objects.get(anchor="list-append").summary, "Админд зассан")

    def test_empty_database_is_left_to_seed(self):
        call_command("upgrade_content", stdout=StringIO())
        self.assertFalse(Section.objects.exists())
        call_command("seed_initial", stdout=StringIO())
        self.assertTrue(Section.objects.filter(slug="testing").exists())

    def test_new_objects_get_fresh_ids_after_upgrade(self):
        self.make_legacy_content()
        call_command("upgrade_content", stdout=StringIO())
        section = Section.objects.create(slug="extra", title="Нэмэлт", order=50)
        self.assertGreater(section.pk, 21)
