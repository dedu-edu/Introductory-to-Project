from django.contrib import admin

from .models import Report


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ["created_at", "page_path", "entry_anchor", "short_message", "status"]
    list_filter = ["status", "page_path"]
    list_editable = ["status"]
    readonly_fields = ["page_path", "entry_anchor", "message", "created_at"]

    @admin.display(description="мессеж")
    def short_message(self, report: Report) -> str:
        return report.message[:80]

    def has_add_permission(self, request) -> bool:
        return False
