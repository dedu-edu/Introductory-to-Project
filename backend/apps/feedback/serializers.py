from rest_framework import serializers

from apps.content.models import Entry, Page

from .models import Report


class ReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Report
        fields = ["page_path", "entry_anchor", "message"]

    def validate_message(self, value: str) -> str:
        value = value.strip()
        if len(value) < 5:
            raise serializers.ValidationError("Мессеж хэт богино байна (5-аас доошгүй тэмдэгт).")
        return value

    def validate_page_path(self, value: str) -> str:
        section, _, slug = value.strip("/").partition("/")
        if not Page.objects.filter(section__slug=section, slug=slug, is_published=True).exists():
            raise serializers.ValidationError("Ийм хуудас олдсонгүй.")
        return f"{section}/{slug}"

    def validate(self, attrs: dict) -> dict:
        anchor = attrs.get("entry_anchor")
        if anchor and not Entry.objects.filter(anchor=anchor).exists():
            raise serializers.ValidationError({"entry_anchor": "Ийм method олдсонгүй."})
        return attrs
