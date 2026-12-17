"""python manage.py upgrade_content — хуучин (v4) агуулгыг шинэ 12 сэдэвт бүтцээр НЭГ УДАА солино.

Render-ийн build бүрт ажилладаг (build.sh). Өгөгдлийн санд хуучин "builtins" бүлэг байгаа
үед л ажиллана: бүх бүлэг, хуудас, method, жишээ, нэр томьёог устгаад initial_content,
initial_terms fixture-ийг ачаална. Шинэ бүтэцтэй (эсвэл хоосон) бол юу ч хийхгүй.

Анхаар: хуучин агуулгад админд хийсэн засвар устана. Хэрэглэгчийн "Алдаа мэдээлэх"
мэдэгдлүүд (feedback) ба админ хэрэглэгчид хөндөгдөхгүй.
"""

from django.core.management import call_command
from django.core.management.base import BaseCommand
from django.db import transaction

from apps.content.models import Entry, Example, Page, Section
from apps.glossary.models import Term

LEGACY_SECTION = "builtins"  # v4-д л байсан бүлэг; v6-д байхгүй


class Command(BaseCommand):
    help = "v4 бүтэцтэй агуулгыг v6-ийн 12 сэдэвт бүтцээр нэг удаа солино."

    def handle(self, *args, **options) -> None:
        if not Section.objects.filter(slug=LEGACY_SECTION).exists():
            self.stdout.write("Агуулга шинэ бүтэцтэй — алгасав.")
            return
        with transaction.atomic():
            Term.objects.all().delete()
            Example.objects.all().delete()
            Entry.objects.all().delete()
            Page.objects.all().delete()
            Section.objects.all().delete()
            call_command("loaddata", "initial_content", "initial_terms", stdout=self.stdout)
        self.stdout.write(self.style.SUCCESS("Агуулгыг 12 сэдэвт бүтцээр шинэчиллээ."))
