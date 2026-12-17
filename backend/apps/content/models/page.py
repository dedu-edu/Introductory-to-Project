from django.db import models

from .section import Section

DEFAULT_PYTHON_VERSION = "3.13–3.15"


class Page(models.Model):
    """Сайтын нэг хуудас (PAGE). URL: /<section>/<slug>."""

    section = models.ForeignKey(Section, on_delete=models.PROTECT, related_name="pages", verbose_name="бүлэг")
    slug = models.SlugField("slug", max_length=60, help_text="URL-д: /builtins/list")
    title = models.CharField("гарчиг", max_length=80)
    summary = models.CharField("товч тайлбар", max_length=200, blank=True, help_text="Хайлтын илэрц, meta description")
    body_md = models.TextField(
        "оршил (Markdown)",
        blank=True,
        help_text="Method-уудын өмнө харагдах текст. Сануулга: ':::tip Гарчиг' … ':::' мөрүүдийн хооронд.",
    )
    python_version = models.CharField("Python хувилбар", max_length=20, default=DEFAULT_PYTHON_VERSION)
    updated = models.DateField("шинэчилсэн", auto_now=True)
    order = models.PositiveSmallIntegerField("дараалал", default=0)
    is_published = models.BooleanField("нийтлэх", default=True)

    class Meta:
        ordering = ["section__order", "order", "title"]
        constraints = [models.UniqueConstraint(fields=["section", "slug"], name="unique_page_slug_in_section")]
        verbose_name = "хуудас"
        verbose_name_plural = "хуудсууд"

    def __str__(self) -> str:
        return self.title

    @property
    def path(self) -> str:
        """Frontend-ийн зам, жишээ нь builtins/list."""
        return f"{self.section.slug}/{self.slug}"
