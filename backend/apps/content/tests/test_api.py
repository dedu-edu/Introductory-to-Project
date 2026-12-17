"""Агуулгын API (FR-01, FR-02, FR-05, TC-14)."""

from django.test import TestCase


class ContentApiTests(TestCase):
    fixtures = ["initial_content", "initial_terms"]

    def test_nav_lists_sections_in_order(self):
        data = self.client.get("/api/nav").json()
        self.assertEqual([s["slug"] for s in data], ["getting-started", "builtins", "oop"])
        self.assertIn({"slug": "list", "title": "list — жагсаалт", "path": "builtins/list"}, data[1]["pages"])

    def test_page_detail_has_entries_with_examples(self):
        response = self.client.get("/api/pages/builtins/list")
        self.assertEqual(response.status_code, 200)
        page = response.json()
        self.assertEqual(page["python_version"], "3.13–3.15")
        self.assertRegex(page["updated"], r"^\d{4}-\d{2}-\d{2}$")
        first = page["entries"][0]
        self.assertEqual((first["anchor"], first["name"], first["group"]), ("list-append", "append()", "Элемент нэмэх"))
        self.assertTrue(first["signature"] and first["description_md"] and first["examples"])
        self.assertEqual(page["previous"]["path"], "builtins/str")
        self.assertEqual(page["next"]["path"], "builtins/dict")

    def test_every_entry_has_syntax_description_and_example(self):
        for path in ["builtins/functions", "builtins/str", "builtins/list", "builtins/dict", "oop/classes"]:
            for entry in self.client.get(f"/api/pages/{path}").json()["entries"]:
                with self.subTest(entry=entry["anchor"]):
                    self.assertTrue(entry["signature"] and entry["description_md"] and entry["examples"])

    def test_unknown_page_returns_404(self):
        self.assertEqual(self.client.get("/api/pages/builtins/nope").status_code, 404)

    def test_unpublished_page_is_hidden(self):
        from apps.content.models import Page

        Page.objects.filter(slug="dict").update(is_published=False)
        self.assertEqual(self.client.get("/api/pages/builtins/dict").status_code, 404)
        slugs = [p["slug"] for p in self.client.get("/api/nav").json()[1]["pages"]]
        self.assertNotIn("dict", slugs)

    def test_section_detail_and_stats(self):
        section = self.client.get("/api/sections/builtins").json()
        self.assertEqual(len(section["pages"]), 4)
        stats = self.client.get("/api/stats").json()
        self.assertGreaterEqual(stats["entries"], 45)  # төслийн саналын зорилт
        self.assertEqual(stats["oop_pages"], 6)
        self.assertGreaterEqual(stats["terms"], 40)

    def test_api_is_read_only(self):
        self.assertEqual(self.client.post("/api/pages/builtins/list", {}).status_code, 405)

    def test_api_sets_no_cookies(self):
        """NFR-03: cookie 0."""
        self.assertEqual(len(self.client.get("/api/pages/builtins/list").cookies), 0)
