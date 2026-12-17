from django import forms
from django.contrib import admin, messages
from django.db import models

from apps.content.models import Entry, Example
from apps.content.services.example_runner import run_code

from .widgets import CODE_TEXTAREA, TEXT_OVERRIDES


class AtLeastOneExampleFormSet(forms.BaseInlineFormSet):
    """FR-01: method бүр 1-ээс доошгүй жишээтэй."""

    def clean(self) -> None:
        super().clean()
        alive = [
            form
            for form in self.forms
            if form.cleaned_data and not form.cleaned_data.get("DELETE") and form.cleaned_data.get("code")
        ]
        if not alive:
            raise forms.ValidationError("Method бүр дор хаяж нэг жишээтэй байх ёстой.")


class ExampleInline(admin.StackedInline):
    model = Example
    formset = AtLeastOneExampleFormSet
    fields = ["order", "code", "expected_output", "skip_run"]
    extra = 0
    min_num = 1
    formfield_overrides = {models.TextField: {"widget": CODE_TEXTAREA}}


@admin.register(Entry)
class EntryAdmin(admin.ModelAdmin):
    list_display = ["name", "page", "group", "anchor", "order", "example_count"]
    list_filter = ["page__section", "page"]
    list_editable = ["order"]
    search_fields = ["name", "anchor", "summary", "description_md"]
    fieldsets = [
        (None, {"fields": ["page", "group", "order", "name", "anchor", "summary"]}),
        ("Синтакс", {"fields": ["signature", "params_md", "returns"]}),
        ("Тайлбар", {"fields": ["description_md", "note_md"]}),
    ]
    formfield_overrides = TEXT_OVERRIDES
    inlines = [ExampleInline]
    actions = ["run_examples"]

    def formfield_for_dbfield(self, db_field, request, **kwargs):
        if db_field.name == "signature":
            kwargs["widget"] = CODE_TEXTAREA
        return super().formfield_for_dbfield(db_field, request, **kwargs)

    @admin.display(description="жишээ")
    def example_count(self, entry: Entry) -> int:
        return entry.examples.count()

    @admin.action(description="Сонгосон method-уудын жишээг ажиллуулж шалгах")
    def run_examples(self, request, queryset) -> None:
        if not request.user.is_superuser:
            self.message_user(request, "Зөвхөн superuser жишээ ажиллуулна.", messages.ERROR)
            return
        passed = failed = 0
        for example in Example.objects.filter(entry__in=queryset, skip_run=False).select_related("entry"):
            result = run_code(example.code)
            if result.ok and (not example.expected_output or result.output_matches(example.expected_output)):
                passed += 1
                continue
            failed += 1
            reason = result.error or "гаралт таарахгүй"
            self.message_user(request, f"{example.entry.name}: {reason}", messages.ERROR)
        level = messages.SUCCESS if not failed else messages.WARNING
        self.message_user(request, f"{passed} жишээ амжилттай, {failed} алдаатай.", level)
