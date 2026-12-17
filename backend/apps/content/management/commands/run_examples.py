"""python manage.py run_examples — бүх жишээ кодыг ажиллуулж шалгана (FR-07).

Method-ийн жишээ (Example) болон хуудасны оршил доторх ```python блокийг
тус бүрийг тусдаа процесст ажиллуулна. Нэг жишээний алдаа бусдыг зогсоохгүй.

Exit code: 0 — алдаагүй, 1 — алдаатай жишээ байна.
"""

import sys

from django.conf import settings
from django.core.management.base import BaseCommand

from apps.content.models import Example, Page
from apps.content.services.example_runner import run_code
from apps.content.services.markdown_blocks import python_blocks


class Command(BaseCommand):
    help = "Жишээ кодыг ажиллуулж, алдаа, хугацаа хэтрэлт, гаралтын зөрүүг мэдээлнэ."

    def add_arguments(self, parser) -> None:
        parser.add_argument("--timeout", type=float, default=settings.EXAMPLE_TIMEOUT_SECONDS)
        parser.add_argument("--no-output-check", action="store_true", help="гаралтыг харьцуулахгүй")

    def handle(self, *args, timeout: float, no_output_check: bool, **options) -> None:
        jobs = []  # (байршил, код, хүлээгдэх гаралт, алгасах)
        for example in Example.objects.select_related("entry__page__section"):
            where = f"{example.entry.page.path}#{example.entry.anchor} (жишээ {example.order + 1})"
            jobs.append((where, example.code, example.expected_output, example.skip_run))
        for page in Page.objects.select_related("section"):
            for block in python_blocks(page.body_md):
                jobs.append((f"{page.path} оршил, мөр {block.line}", block.code, block.expected_output, block.skip))

        skipped = failed = 0
        for where, code, expected, skip in jobs:
            if skip:
                skipped += 1
                continue
            result = run_code(code, timeout=timeout)
            if not result.ok:
                failed += 1
                line = f", кодын мөр {result.line}" if result.line else ""
                self.stdout.write(self.style.ERROR(f"{where}{line}: {result.error}"))
            elif expected and not no_output_check and not result.output_matches(expected):
                failed += 1
                self.stdout.write(
                    self.style.ERROR(f"{where}: OUTPUT хүлээгдсэн {expected!r}, гарсан {result.stdout.rstrip()!r}")
                )

        self.stdout.write(f"{len(jobs)} жишээ, {skipped} алгассан, {failed} алдаатай.")
        if failed:
            sys.exit(1)
