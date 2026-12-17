from django.urls import path

from . import views

urlpatterns = [
    path("health", views.health, name="health"),
    path("nav", views.nav, name="nav"),
    path("stats", views.stats, name="stats"),
    path("sections/<slug:section>", views.section_detail, name="section-detail"),
    path("pages/<slug:section>/<slug:slug>", views.page_detail, name="page-detail"),
]
