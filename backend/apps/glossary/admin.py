from django.contrib import admin

from .models import Term


@admin.register(Term)
class TermAdmin(admin.ModelAdmin):
    list_display = ["term_en", "term_mn", "definition_mn"]
    search_fields = ["term_en", "term_mn", "definition_mn"]
    filter_horizontal = ["see_also", "pages"]
