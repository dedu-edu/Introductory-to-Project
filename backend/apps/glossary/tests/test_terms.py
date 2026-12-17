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
        self.assertIn("builtins/list", [p["path"] for p in method["pages"]])

    def test_term_en_must_be_lowercase(self):
        with self.assertRaises(ValidationError):
            Term(term_en="Method", term_mn="шинэ", definition_mn="x").full_clean()
