from django.db import models


class Section(models.Model):
    """Зүүн цэсний нэг бүлэг: Эхлэх, Built-in төрлүүд, Класс ба OOP."""

    slug = models.SlugField("slug", max_length=40, unique=True, help_text="URL-д: /builtins")
    title = models.CharField("гарчиг", max_length=80)
    description_md = models.TextField("тойм (Markdown)", blank=True)
    order = models.PositiveSmallIntegerField("дараалал", default=0)

    class Meta:
        ordering = ["order", "title"]
        verbose_name = "цэсний бүлэг"
        verbose_name_plural = "цэсний бүлгүүд"

    def __str__(self) -> str:
        return self.title
