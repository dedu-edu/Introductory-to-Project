from rest_framework import serializers

from .models import Term


class TermSerializer(serializers.ModelSerializer):
    anchor = serializers.CharField(read_only=True)
    see_also = serializers.SerializerMethodField()
    pages = serializers.SerializerMethodField()

    class Meta:
        model = Term
        fields = ["term_en", "term_mn", "definition_mn", "anchor", "see_also", "pages"]

    def get_see_also(self, term: Term) -> list[str]:
        """Нуусан хуудастай (жишээ нь OOP) нэр томьёо руу холбоос өгөхгүй."""
        return [other.term_en for other in term.see_also.all() if any(p.is_published for p in other.pages.all())]

    def get_pages(self, term: Term) -> list[dict]:
        return [{"path": page.path, "title": page.title} for page in term.pages.all() if page.is_published]
