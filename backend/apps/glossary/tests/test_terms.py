"""Нэр томьёоны толь (FR-04, TC-08)."""

from django.core.exceptions import ValidationError
from django.test import TestCase

from apps.glossary.models import Term


class TermTests(TestCase):
    fixtures = ["initial_content", "initial_terms"]

    def test_terms_sorted_alphabetically(self):
        terms = self.client.get("/api/terms").json()
        names = [t["term_en"] for t in terms]
        self.assertGreaterEqual(len(names), 40)
        self.assertEqual(names, sorted(names))
        method = next(t for t in terms if t["term_en"] == "method")
        self.assertEqual(method["anchor"], "term-method")
        self.assertIn("function", method["see_also"])
        self.assertIn("lists/list", [p["path"] for p in method["pages"]])

    def test_new_topic_terms_and_hidden_oop_terms(self):
        names = {t["term_en"]: t for t in self.client.get("/api/terms").json()}
        self.assertIn("files-json/files", [p["path"] for p in names["json"]["pages"]])
        self.assertIn("nested loop", names["loop"]["see_also"])
        for hidden in ["inheritance", "self", "class"]:
            self.assertNotIn(hidden, names)
        for term in names.values():
            self.assertTrue(term["pages"], term["term_en"])
            self.assertTrue(set(term["see_also"]) <= set(names), term["term_en"])

    def test_term_en_must_be_lowercase(self):
        with self.assertRaises(ValidationError):
            Term(term_en="Method", term_mn="шинэ", definition_mn="x").full_clean()
