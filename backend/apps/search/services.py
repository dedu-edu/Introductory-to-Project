"""Монгол ба англи түлхүүр үгээр хайх (FR-03).

Агуулга цөөн (~100 бичлэг) тул бичлэгийг санах ойд ачаалж, Python-ий
casefold()-оор харьцуулна. Ингэснээр PostgreSQL-ийн locale-оос үл хамааран
кирилл том, жижиг үсгийг зөв ялгана. Агуулга мянга давбал PostgreSQL-ийн
full-text search руу шилжүүлнэ.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass

from apps.content.models import Entry, Page
from apps.glossary.models import visible_terms

MIN_QUERY_LENGTH = 2
MAX_RESULTS = 20


@dataclass
class Hit:
    kind: str  # entry | page | term
    title: str
    context: str  # бүлэг / хуудасны нэр
    url: str
    snippet: str
    score: float = 0.0

    def as_dict(self) -> dict:
        data = asdict(self)
        data.pop("score")
        return data


def _score_field(value: str, tokens: list[str], exact: float, prefix: float, contains: float) -> float:
    text = value.casefold()
    if not text:
        return 0.0
    whole = " ".join(tokens)
    if text == whole or text.rstrip("()") == whole:
        return exact
    total = 0.0
    for token in tokens:
        if text.startswith(token):
            total += prefix
        elif token in text:
            total += contains
    return total


def _score(fields: list[tuple[str, float, float, float]], tokens: list[str]) -> float:
    """Бүх токен ядаж нэг талбарт олдох ёстой; олдвол оноог нийлүүлнэ."""
    haystack = " ".join(value.casefold() for value, *_ in fields)
    if not all(token in haystack for token in tokens):
        return 0.0
    return sum(_score_field(value, tokens, *weights) for value, *weights in fields)


def search(query: str) -> list[Hit]:
    tokens = query.casefold().split()
    if len(" ".join(tokens)) < MIN_QUERY_LENGTH:
        return []

    hits: list[Hit] = []
    entries = Entry.objects.select_related("page__section").filter(page__is_published=True)
    for entry in entries:
        score = _score(
            [
                (entry.name, 100, 60, 40),
                (entry.anchor.replace("-", " "), 30, 20, 15),
                (entry.group, 25, 25, 25),
                (entry.summary, 30, 30, 30),
                (entry.signature, 15, 15, 15),
                (entry.description_md, 10, 10, 10),
            ],
            tokens,
        )
        if score:
            hits.append(
                Hit("entry", entry.name, f"{entry.page.section.title} / {entry.page.title}",
                    f"/{entry.page.path}#{entry.anchor}", entry.summary, score)
            )

    for page in Page.objects.select_related("section").filter(is_published=True):
        score = _score(
            [(page.title, 90, 70, 50), (page.summary, 20, 20, 20), (page.body_md, 5, 5, 5)],
            tokens,
        )
        if score:
            hits.append(Hit("page", page.title, page.section.title, f"/{page.path}", page.summary, score))

    for term in visible_terms():
        score = _score(
            [(term.term_en, 45, 30, 20), (term.term_mn, 45, 30, 20), (term.definition_mn, 5, 5, 5)],
            tokens,
        )
        if score:
            hits.append(Hit("term", f"{term.term_en} — {term.term_mn}", "Нэр томьёо",
                            f"/glossary#{term.anchor}", term.definition_mn, score))

    hits.sort(key=lambda hit: -hit.score)  # sort тогтвортой: тэнцүү бол анхны дараалал
    return hits[:MAX_RESULTS]
