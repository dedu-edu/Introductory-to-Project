"""URL-ийн үндсэн хүснэгт. API бүгд /api/ дор, админ /admin/ дор."""

from django.conf import settings
from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "Python Монгол лавлах — админ"
admin.site.site_title = "Python Монгол лавлах"
admin.site.index_title = "Агуулгын удирдлага"
admin.site.site_url = settings.FRONTEND_URL  # "Сайтаас харах" → Next.js сайт

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("apps.content.api.urls")),
    path("api/", include("apps.glossary.urls")),
    path("api/", include("apps.search.urls")),
    path("api/", include("apps.feedback.urls")),
]
