from rest_framework import serializers

from apps.content.models import Entry, Example, Page, Section


class ExampleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Example
        fields = ["id", "code", "expected_output", "skip_run"]


class EntrySerializer(serializers.ModelSerializer):
    examples = ExampleSerializer(many=True, read_only=True)

    class Meta:
        model = Entry
        fields = [
            "anchor",
            "name",
            "group",
            "summary",
            "signature",
            "params_md",
            "returns",
            "description_md",
            "note_md",
            "examples",
        ]


class PageLinkSerializer(serializers.ModelSerializer):
    """Цэс, жагсаалтад хэрэглэх товч хэлбэр."""

    path = serializers.CharField(read_only=True)
    entry_count = serializers.IntegerField(read_only=True, required=False)

    class Meta:
        model = Page
        fields = ["slug", "title", "summary", "path", "entry_count"]


class SectionNavSerializer(serializers.ModelSerializer):
    pages = serializers.SerializerMethodField()

    class Meta:
        model = Section
        fields = ["slug", "title", "pages"]

    def get_pages(self, section: Section) -> list[dict]:
        pages = [page for page in section.pages.all() if page.is_published]
        return [{"slug": page.slug, "title": page.title, "path": page.path} for page in pages]


class SectionDetailSerializer(serializers.ModelSerializer):
    pages = serializers.SerializerMethodField()

    class Meta:
        model = Section
        fields = ["slug", "title", "description_md", "pages"]

    def get_pages(self, section: Section) -> list[dict]:
        return PageLinkSerializer(self.context["pages"], many=True).data


class TermLinkSerializer(serializers.Serializer):
    term_en = serializers.CharField()
    term_mn = serializers.CharField()
    anchor = serializers.CharField()


class PageDetailSerializer(serializers.ModelSerializer):
    section = serializers.SerializerMethodField()
    path = serializers.CharField(read_only=True)
    entries = EntrySerializer(many=True, read_only=True)
    terms = TermLinkSerializer(many=True, read_only=True)
    previous = serializers.SerializerMethodField()
    next = serializers.SerializerMethodField()

    class Meta:
        model = Page
        fields = [
            "slug",
            "title",
            "summary",
            "path",
            "section",
            "body_md",
            "python_version",
            "updated",
            "entries",
            "terms",
            "previous",
            "next",
        ]

    def get_section(self, page: Page) -> dict:
        return {"slug": page.section.slug, "title": page.section.title}

    def _neighbour(self, offset: int) -> dict | None:
        ordered: list[Page] = self.context.get("ordered_pages", [])
        page = self.instance
        try:
            index = next(i for i, item in enumerate(ordered) if item.pk == page.pk)
        except StopIteration:
            return None
        target = index + offset
        if 0 <= target < len(ordered):
            return {"title": ordered[target].title, "path": ordered[target].path}
        return None

    def get_previous(self, page: Page) -> dict | None:
        return self._neighbour(-1)

    def get_next(self, page: Page) -> dict | None:
        return self._neighbour(1)
