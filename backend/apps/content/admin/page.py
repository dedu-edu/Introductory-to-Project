from django.contrib import admin

from apps.content.models import Entry, Page

from .widgets import TEXT_OVERRIDES


class EntryInline(admin.TabularInline):
    model = Entry
    fields = ["order", "name", "anchor", "group", "summary"]
    extra = 0
    show_change_link = True
    ordering = ["order"]


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ["title", "section", "slug", "order", "entry_count", "updated", "is_published"]
    list_filter = ["section", "is_published"]
    list_editable = ["order", "is_published"]
    search_fields = ["title", "summary", "body_md"]
    readonly_fields = ["updated"]
    formfield_overrides = TEXT_OVERRIDES
    inlines = [EntryInline]

    @admin.display(description="method")
    def entry_count(self, page: Page) -> int:
        return page.entries.count()
