from django.core.exceptions import ValidationError
from django.db import models

from apps.content.models import Page


class Term(models.Model):
    """Нэр томьёо (TERM). Хуудастай олон-олон холбоотой (PAGE_TERM)."""

    term_en = models.CharField("англи нэр", max_length=60, unique=True, help_text="жижиг үсгээр")
    term_mn = models.CharField("Монгол орчуулга", max_length=60, unique=True)
    definition_mn = models.CharField("тайлбар", max_length=300)
    see_also = models.ManyToManyField("self", symmetrical=False, blank=True, verbose_name="холбоотой нэр томьёо")
    pages = models.ManyToManyField(Page, blank=True, related_name="terms", verbose_name="хэрэглэгдсэн хуудсууд")

    class Meta:
        ordering = ["term_en"]
        verbose_name = "нэр томьёо"
        verbose_name_plural = "нэр томьёо"

    def __str__(self) -> str:
        return f"{self.term_en} — {self.term_mn}"

    @property
    def anchor(self) -> str:
        return "term-" + self.term_en.replace(" ", "-")

    def clean(self) -> None:
        if self.term_en != self.term_en.lower():
            raise ValidationError({"term_en": "Англи нэрийг жижиг үсгээр бичнэ."})


def visible_terms():
    """Ядаж нэг нийтэлсэн хуудастай нэр томьёо. Нуусан бүлгийн (OOP) нэр томьёо толь, хайлтад гарахгүй."""
    return Term.objects.filter(pages__is_published=True).distinct()
