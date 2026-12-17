"""Агуулгын шалгалт ба админы дүрэм (FR-08, TC-01)."""

from django.contrib.auth.models import User
from django.test import TestCase

from apps.content.models import Entry, Example
from apps.content.services.content_checks import check_all


class ContentCheckTests(TestCase):
    fixtures = ["initial_content", "initial_terms"]

    def test_seed_content_is_clean(self):
        self.assertEqual(check_all(), [])

    def test_tc01_entry_without_example_is_reported(self):
        Example.objects.filter(entry__anchor="list-pop").delete()
        issues = check_all()
        self.assertEqual([i.code for i in issues], ["SEC-01"])
        self.assertIn("Жишээ", issues[0].message)

    def test_admin_refuses_entry_without_example(self):
        admin = User.objects.create_superuser("admin", "a@example.com", "pass12345")
        self.client.force_login(admin)
        entry = Entry.objects.get(anchor="list-clear")
        example = entry.examples.get()
        url = f"/admin/content/entry/{entry.pk}/change/"
        form = {
            "page": entry.page_id, "group": entry.group, "order": entry.order, "name": entry.name,
            "anchor": entry.anchor, "summary": entry.summary, "signature": entry.signature,
            "params_md": entry.params_md, "returns": entry.returns, "description_md": entry.description_md,
            "note_md": entry.note_md,
            "examples-TOTAL_FORMS": "1", "examples-INITIAL_FORMS": "1",
            "examples-MIN_NUM_FORMS": "1", "examples-MAX_NUM_FORMS": "1000",
            "examples-0-id": example.pk, "examples-0-entry": entry.pk, "examples-0-order": 0,
            "examples-0-code": example.code, "examples-0-expected_output": "", "examples-0-DELETE": "on",
        }
        response = self.client.post(url, form)
        self.assertEqual(response.status_code, 200)  # хадгалаагүй, алдаатай форм буцсан
        self.assertTrue(Example.objects.filter(pk=example.pk).exists())
