"""Алдаа мэдээлэх (UR-08, FR-09, NFR-03)."""

from django.core.cache import cache
from django.test import TestCase

from apps.feedback.models import Report


class ReportTests(TestCase):
    fixtures = ["initial_content", "initial_terms"]

    def setUp(self):
        cache.clear()

    def post(self, **data):
        return self.client.post("/api/reports", data, content_type="application/json")

    def test_valid_report_is_saved(self):
        response = self.post(page_path="builtins/list", entry_anchor="list-append", message="Жишээний гаралт буруу байна.")
        self.assertEqual(response.status_code, 201)
        report = Report.objects.get()
        self.assertEqual((report.page_path, report.status), ("builtins/list", "new"))

    def test_unknown_page_rejected(self):
        self.assertEqual(self.post(page_path="nope/page", message="Алдаа байна.").status_code, 400)

    def test_short_message_rejected(self):
        self.assertEqual(self.post(page_path="builtins/list", message="  a ").status_code, 400)

    def test_no_personal_data_is_stored(self):
        fields = {f.name for f in Report._meta.get_fields()}
        self.assertFalse(fields & {"email", "name", "ip", "ip_address", "user"})
