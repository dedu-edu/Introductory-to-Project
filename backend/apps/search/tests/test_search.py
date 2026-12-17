"""Хайлт (FR-03, TC-06)."""

from django.test import TestCase


class SearchTests(TestCase):
    fixtures = ["initial_content", "initial_terms"]

    def top_urls(self, query, n=3):
        data = self.client.get("/api/search", {"q": query}).json()
        return [hit["url"] for hit in data["results"][:n]]

    def test_tc06_correct_page_in_top_three(self):
        cases = {
            "append": "/builtins/list#list-append",
            "нэмэх": "/builtins/list#",
            "удамшил": "/oop/inheritance",
            "inheritance": "/oop/inheritance",
        }
        for query, expected in cases.items():
            with self.subTest(query=query):
                self.assertTrue(any(url.startswith(expected) for url in self.top_urls(query)), self.top_urls(query))

    def test_method_name_is_first_result(self):
        self.assertEqual(self.top_urls("split", 1), ["/builtins/str#str-split"])
        self.assertEqual(self.top_urls("__init__", 1), ["/oop/init#oop-init"])

    def test_cyrillic_is_case_insensitive(self):
        self.assertEqual(self.top_urls("УДАМШИЛ"), self.top_urls("удамшил"))

    def test_word_stem_matches(self):
        self.assertTrue(self.top_urls("нэм"))

    def test_short_query_returns_nothing(self):
        data = self.client.get("/api/search", {"q": "a"}).json()
        self.assertEqual(data["count"], 0)

    def test_no_results(self):
        data = self.client.get("/api/search", {"q": "zzqqxx"}).json()
        self.assertEqual(data["results"], [])

    def test_special_characters_are_plain_text(self):
        response = self.client.get("/api/search", {"q": "<script>"})
        self.assertEqual(response.status_code, 200)
