from django import forms
from django.db import models

CODE_TEXTAREA = forms.Textarea(
    attrs={"rows": 8, "cols": 90, "style": "font-family: ui-monospace, Consolas, monospace; font-size: 13px;"}
)
MARKDOWN_TEXTAREA = forms.Textarea(attrs={"rows": 5, "cols": 90})

TEXT_OVERRIDES = {models.TextField: {"widget": MARKDOWN_TEXTAREA}}
