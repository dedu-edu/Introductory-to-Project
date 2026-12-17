from rest_framework import serializers

from .models import Term


class TermSerializer(serializers.ModelSerializer):
    anchor = serializers.CharField(read_only=True)
    see_also = serializers.SlugRelatedField(many=True, read_only=True, slug_field="term_en")
    pages = serializers.SerializerMethodField()

    class Meta:
        model = Term
        fields = ["term_en", "term_mn", "definition_mn", "anchor", "see_also", "pages"]

    def get_pages(self, term: Term) -> list[dict]:
        return [{"path": page.path, "title": page.title} for page in term.pages.all() if page.is_published]
