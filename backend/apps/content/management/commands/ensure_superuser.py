"""python manage.py ensure_superuser — админ хэрэглэгчийг орчны хувьсагчаас үүсгэнэ.

DJANGO_SUPERUSER_USERNAME, DJANGO_SUPERUSER_PASSWORD (заавал), DJANGO_SUPERUSER_EMAIL.
Хэрэглэгч аль хэдийн байвал юу ч өөрчлөхгүй. Render-ийн үнэгүй хувилбарт Shell
байхгүй тул createsuperuser-ийн оронд build үед ажиллуулна.
"""

import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "DJANGO_SUPERUSER_* хувьсагчаар админ хэрэглэгч үүсгэнэ (байхгүй бол)."

    def handle(self, *args, **options) -> None:
        username = os.environ.get("DJANGO_SUPERUSER_USERNAME", "").strip()
        password = os.environ.get("DJANGO_SUPERUSER_PASSWORD", "")
        if not username or not password:
            self.stdout.write("DJANGO_SUPERUSER_USERNAME / PASSWORD тохируулаагүй — алгасав.")
            return
        User = get_user_model()
        if User.objects.filter(username=username).exists():
            self.stdout.write(f"'{username}' хэрэглэгч аль хэдийн байна — алгасав.")
            return
        User.objects.create_superuser(username, os.environ.get("DJANGO_SUPERUSER_EMAIL", ""), password)
        self.stdout.write(self.style.SUCCESS(f"'{username}' админ хэрэглэгч үүсгэлээ."))
