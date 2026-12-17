from django.db import models

from .entry import Entry


class Example(models.Model):
    """Жишээ код ба хүлээгдэх гаралт (EXAMPLE). manage.py run_examples шалгана."""

    entry = models.ForeignKey(Entry, on_delete=models.CASCADE, related_name="examples", verbose_name="method")
    code = models.TextField("код", help_text="Ажилладаг Python код. Гаралтыг доорх талбарт бичнэ.")
    expected_output = models.TextField(
        "хүлээгдэх гаралт",
        blank=True,
        help_text="Кодыг ажиллуулахад гарах текст. Хоосон бол гаралтыг шалгахгүй.",
    )
    skip_run = models.BooleanField(
        "автомат шалгалтаас алгасах",
        default=False,
        help_text="input() зэрэг гараас утга авдаг жишээнд.",
    )
    order = models.PositiveSmallIntegerField("дараалал", default=0)

    class Meta:
        ordering = ["entry", "order", "id"]
        verbose_name = "жишээ"
        verbose_name_plural = "жишээнүүд"

    def __str__(self) -> str:
        return f"{self.entry.name} — жишээ {self.order + 1}"
