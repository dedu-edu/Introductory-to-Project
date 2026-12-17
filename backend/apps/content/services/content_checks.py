"""Агуулгын бүрэн бүтэн байдлын шалгалт (FR-08, MOD-01 — өгөгдлийн сан дээр).

Алдааны код:
    FM-01   хуудасны заавал талбар дутуу (гарчиг, Python хувилбар)
    SEC-01  method-д синтакс, тайлбар эсвэл жишээ дутуу
    TERM-01 нэр томьёо хуудастай холбогдоогүй
"""

from __future__ import annotations

from dataclasses import dataclass

from apps.content.models import Entry, Page
from apps.glossary.models import Term

# "Эхлэх" бүлэг нь заавар (method-гүй); бусад бүх бүлгийн хуудас method / ойлголттой байх ёстой.
GUIDE_SECTIONS = {"getting-started"}


@dataclass(frozen=True)
class Issue:
    where: str
    code: str
    message: str

    def __str__(self) -> str:
        return f"{self.where}: {self.code} {self.message}"


def check_all() -> list[Issue]:
    issues: list[Issue] = []
    for page in Page.objects.select_related("section").filter(is_published=True):
        if not page.title.strip():
            issues.append(Issue(page.path, "FM-01", "гарчиг хоосон"))
        if not page.python_version.strip():
            issues.append(Issue(page.path, "FM-01", "Python хувилбар хоосон"))
        if page.section.slug not in GUIDE_SECTIONS and not page.entries.exists():
            issues.append(Issue(page.path, "SEC-01", "хуудсанд нэг ч method алга"))

    for entry in Entry.objects.select_related("page__section").prefetch_related("examples"):
        where = f"{entry.page.path}#{entry.anchor}"
        missing = [
            label
            for label, value in (("Синтакс", entry.signature), ("Тайлбар", entry.description_md))
            if not value.strip()
        ]
        if not entry.examples.all():
            missing.append("Жишээ")
        if missing:
            issues.append(Issue(where, "SEC-01", f"дутуу: {', '.join(missing)}"))

    for term in Term.objects.prefetch_related("pages"):
        if not term.pages.exists():
            issues.append(Issue(f"term:{term.term_en}", "TERM-01", "аль ч хуудастай холбогдоогүй"))
    return issues
