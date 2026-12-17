"""python manage.py seed_initial — анхны агуулгыг зөвхөн хоосон үед ачаална.

Render-ийн build бүрт ажилладаг. Өгөгдлийн санд агуулга байвал юу ч хийхгүй,
тиймээс админд хийсэн засвар дахин дарагдахгүй.
"""

from django.core.management import call_command
from django.core.management.base import BaseCommand

from apps.content.models import Section


class Command(BaseCommand):
    help = "Өгөгдлийн сан хоосон бол initial_content, initial_terms fixture-ийг ачаална."

    def handle(self, *args, **options) -> None:
        if Section.objects.exists():
            self.stdout.write("Агуулга аль хэдийн байна — алгасав.")
            return
        call_command("loaddata", "initial_content", "initial_terms", stdout=self.stdout)
        self.stdout.write(self.style.SUCCESS("Анхны агуулгыг ачааллаа."))
