"""Жишээ код ажиллуулагч (FR-07, TC-03, TC-04)."""

from io import StringIO

from django.core.management import call_command
from django.test import TestCase

from apps.content.models import Example
from apps.content.services.example_runner import run_code
from apps.content.services.markdown_blocks import python_blocks


class RunnerTests(TestCase):
    def test_good_code(self):
        result = run_code('print("Сайн уу")\n')
        self.assertTrue(result.ok)
        self.assertTrue(result.output_matches("Сайн уу"))

    def test_tc03_error_reports_line(self):
        result = run_code('print("ok")\nprint(1/0)\n')
        self.assertFalse(result.ok)
        self.assertIn("ZeroDivisionError", result.error)
        self.assertEqual(result.line, 2)

    def test_tc04_infinite_loop_times_out(self):
        result = run_code("while True:\n    pass\n", timeout=1)
        self.assertEqual((result.ok, result.error), (False, "TIMEOUT"))
        self.assertLess(result.seconds, 3)

    def test_markdown_blocks(self):
        (block,) = python_blocks('Текст\n\n```python\nprint(1)\n# Гаралт: 1\n```\n\n```text\nx\n```\n')
        self.assertEqual(block.expected_output, "1")
        self.assertEqual(block.line, 3)


class RunExamplesCommandTests(TestCase):
    fixtures = ["initial_content", "initial_terms"]

    def run_command(self):
        out = StringIO()
        try:
            call_command("run_examples", stdout=out)
            code = 0
        except SystemExit as exc:
            code = exc.code
        return code, out.getvalue()

    def test_all_seed_examples_pass(self):
        code, out = self.run_command()
        self.assertEqual(code, 0, out)

    def test_broken_example_fails_command(self):
        Example.objects.filter(entry__anchor="list-append").update(code="print(1/0)\n")
        code, out = self.run_command()
        self.assertEqual(code, 1)
        self.assertIn("builtins/list#list-append", out)

    def test_wrong_expected_output_fails(self):
        Example.objects.filter(entry__anchor="abs").update(expected_output="999")
        code, out = self.run_command()
        self.assertEqual(code, 1)
        self.assertIn("OUTPUT", out)
