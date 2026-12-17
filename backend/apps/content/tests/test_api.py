"""Агуулгын API (FR-01, FR-02, FR-05, TC-14)."""

from django.test import TestCase

# Суурь 12 сэдэв, сурах дарааллаар
TOPICS = [
    "numbers", "conditions", "loops", "strings", "lists", "dicts",
    "sets-tuples", "functions", "nested-loops", "errors", "files-json", "testing",
]


class ContentApiTests(TestCase):
    fixtures = ["initial_content", "initial_terms"]

    def test_nav_lists_sections_in_order(self):
        data = self.client.get("/api/nav").json()
        self.assertEqual([s["slug"] for s in data], ["getting-started", *TOPICS])
        lists = next(s for s in data if s["slug"] == "lists")
        self.assertEqual(lists["title"], "Жагсаалт")
        self.assertIn({"slug": "list", "title": "list — жагсаалт", "path": "lists/list"}, lists["pages"])

    def test_oop_is_hidden_but_kept(self):
        from apps.content.models import Page, Section

        self.assertTrue(Section.objects.filter(slug="oop").exists())
        self.assertEqual(Page.objects.filter(section__slug="oop", is_published=False).count(), 6)
        self.assertNotIn("oop", [s["slug"] for s in self.client.get("/api/nav").json()])
        self.assertEqual(self.client.get("/api/sections/oop").status_code, 404)
        self.assertEqual(self.client.get("/api/pages/oop/classes").status_code, 404)

    def test_page_detail_has_entries_with_examples(self):
        response = self.client.get("/api/pages/lists/list")
        self.assertEqual(response.status_code, 200)
        page = response.json()
        self.assertEqual(page["python_version"], "3.13–3.15")
        self.assertRegex(page["updated"], r"^\d{4}-\d{2}-\d{2}$")
        first = page["entries"][0]
        self.assertEqual((first["anchor"], first["group"]), ("list-create", "Үүсгэх ба хандах"))
        self.assertIn("list-append", [e["anchor"] for e in page["entries"]])
        self.assertTrue(first["signature"] and first["description_md"] and first["examples"])
        self.assertEqual(page["previous"]["path"], "strings/str")
        self.assertEqual(page["next"]["path"], "dicts/dict")

    def test_every_entry_has_syntax_description_and_example(self):
        for section in self.client.get("/api/nav").json()[1:]:
            path = section["pages"][0]["path"]
            entries = self.client.get(f"/api/pages/{path}").json()["entries"]
            self.assertGreaterEqual(len(entries), 5, path)
            for entry in entries:
                with self.subTest(entry=entry["anchor"]):
                    self.assertTrue(entry["signature"] and entry["description_md"] and entry["examples"])

    def test_unknown_page_returns_404(self):
        self.assertEqual(self.client.get("/api/pages/lists/nope").status_code, 404)
        self.assertEqual(self.client.get("/api/pages/builtins/list").status_code, 404)

    def test_unpublished_page_is_hidden(self):
        from apps.content.models import Page

        Page.objects.filter(slug="dict").update(is_published=False)
        self.assertEqual(self.client.get("/api/pages/dicts/dict").status_code, 404)
        self.assertNotIn("dicts", [s["slug"] for s in self.client.get("/api/nav").json()])

    def test_section_detail_and_stats(self):
        section = self.client.get("/api/sections/loops").json()
        self.assertEqual(section["title"], "Давталтын тооцоолол")
        self.assertEqual([p["path"] for p in section["pages"]], ["loops/for-while"])
        stats = self.client.get("/api/stats").json()
        self.assertGreaterEqual(stats["entries"], 100)
        self.assertEqual(stats["topics"], 12)
        self.assertGreaterEqual(stats["terms"], 40)

    def test_api_is_read_only(self):
        self.assertEqual(self.client.post("/api/pages/lists/list", {}).status_code, 405)

    def test_api_sets_no_cookies(self):
        """NFR-03: cookie 0."""
        self.assertEqual(len(self.client.get("/api/pages/lists/list").cookies), 0)
