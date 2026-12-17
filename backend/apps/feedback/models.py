from django.db import models


class Report(models.Model):
    """Хэрэглэгчийн "Алдаа мэдээлэх" мэдэгдэл (UR-08, FR-09).

    NFR-03: нэр, имэйл, IP зэрэг хувийн мэдээлэл хадгалахгүй — зөвхөн хуудас ба мессеж.
    """

    class Status(models.TextChoices):
        NEW = "new", "Шинэ"
        FIXED = "fixed", "Зассан"
        REJECTED = "rejected", "Татгалзсан"

    page_path = models.CharField("хуудас", max_length=120)
    entry_anchor = models.CharField("method", max_length=60, blank=True)
    message = models.TextField("мессеж", max_length=1000)
    status = models.CharField("төлөв", max_length=10, choices=Status.choices, default=Status.NEW)
    created_at = models.DateTimeField("илгээсэн", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "алдааны мэдэгдэл"
        verbose_name_plural = "алдааны мэдэгдлүүд"

    def __str__(self) -> str:
        return f"{self.page_path} — {self.message[:40]}"
