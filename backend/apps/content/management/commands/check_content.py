"""python manage.py check_content — агуулгын бүрэн бүтэн байдал (FR-08).

Exit code: 0 — алдаагүй, 1 — алдаа илэрсэн.
"""

import sys

from django.core.management.base import BaseCommand

from apps.content.models import Entry, Page
from apps.content.services.content_checks import check_all
from apps.glossary.models import Term


class Command(BaseCommand):
    help = "Хуудас, method, нэр томьёоны бүрэн бүтэн байдлыг шалгана (FM-01, SEC-01, TERM-01)."

    def handle(self, *args, **options) -> None:
        issues = check_all()
        for issue in issues:
            self.stdout.write(self.style.ERROR(str(issue)))
        self.stdout.write(
            f"{Page.objects.count()} хуудас, {Entry.objects.count()} method, "
            f"{Term.objects.count()} нэр томьёо шалгав — алдаа {len(issues)}."
        )
        if issues:
            sys.exit(1)
