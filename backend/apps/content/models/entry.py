from django.core.exceptions import ValidationError
from django.db import models

from .page import Page


class Entry(models.Model):
    """Нэг method эсвэл функцийн хэсэг (ENTRY): Синтакс → Тайлбар → Жишээ → Анхаарах."""

    page = models.ForeignKey(Page, on_delete=models.CASCADE, related_name="entries", verbose_name="хуудас")
    anchor = models.SlugField(
        "anchor",
        max_length=60,
        unique=True,
        help_text="Хуудас доторх холбоос, жишээ нь list-append → /builtins/list#list-append",
    )
    name = models.CharField("нэр", max_length=60, help_text="list.append() гэх мэт; орчуулахгүй")
    group = models.CharField("дэд бүлэг", max_length=80, blank=True, help_text="Жишээ: Элемент нэмэх")
    summary = models.CharField("нэг өгүүлбэр тайлбар", max_length=200)
    signature = models.TextField("синтакс", help_text="list.append(x)")
    params_md = models.TextField("параметр (Markdown)", blank=True)
    returns = models.CharField("буцаах утга", max_length=200, blank=True)
    description_md = models.TextField("тайлбар (Markdown)")
    note_md = models.TextField("анхаарах (Markdown)", blank=True)
    order = models.PositiveSmallIntegerField("дараалал", default=0)

    class Meta:
        ordering = ["page", "order", "id"]
        verbose_name = "method / функц"
        verbose_name_plural = "method / функцууд"

    def __str__(self) -> str:
        return f"{self.name} — {self.page.title}"

    def clean(self) -> None:
        if self.anchor and self.anchor != self.anchor.lower():
            raise ValidationError({"anchor": "anchor жижиг үсгээр байх ёстой."})
