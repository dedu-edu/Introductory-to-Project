from django.db import connection
from django.db.models import Count, Prefetch
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.request import Request
from rest_framework.response import Response

from apps.content.models import Entry, Example, Page, Section
from apps.glossary.models import Term

from .serializers import PageDetailSerializer, SectionDetailSerializer, SectionNavSerializer

PUBLISHED = Page.objects.filter(is_published=True).select_related("section")


@api_view(["GET"])
def health(request: Request) -> Response:
    """GET /api/health — Render-ийн health check: сервер ба өгөгдлийн сан ажиллаж байгаа эсэх."""
    with connection.cursor() as cursor:
        cursor.execute("SELECT 1")
    return Response({"status": "ok"})


@api_view(["GET"])
def nav(request: Request) -> Response:
    """GET /api/nav — зүүн цэсний бүлэг, хуудсууд (FR-02)."""
    sections = Section.objects.prefetch_related(Prefetch("pages", queryset=PUBLISHED))
    return Response(SectionNavSerializer(sections, many=True).data)


@api_view(["GET"])
def stats(request: Request) -> Response:
    """GET /api/stats — нүүр хуудасны тоон үзүүлэлт."""
    return Response(
        {
            "entries": Entry.objects.filter(page__section__slug="builtins", page__is_published=True).count(),
            "oop_pages": PUBLISHED.filter(section__slug="oop").count(),
            "terms": Term.objects.count(),
            "examples": Example.objects.filter(entry__page__is_published=True).count(),
        }
    )


@api_view(["GET"])
def section_detail(request: Request, section: str) -> Response:
    """GET /api/sections/<section> — бүлгийн тойм ба хуудсууд."""
    obj = get_object_or_404(Section, slug=section)
    pages = PUBLISHED.filter(section=obj).annotate(entry_count=Count("entries"))
    return Response(SectionDetailSerializer(obj, context={"pages": pages}).data)


@api_view(["GET"])
def page_detail(request: Request, section: str, slug: str) -> Response:
    """GET /api/pages/<section>/<slug> — хуудас, method, жишээ, нэр томьёо (FR-01, FR-05)."""
    queryset = PUBLISHED.prefetch_related(
        Prefetch("entries", queryset=Entry.objects.prefetch_related("examples")),
        Prefetch("terms", queryset=Term.objects.order_by("term_en")),
    )
    page = get_object_or_404(queryset, section__slug=section, slug=slug)
    ordered = list(PUBLISHED.order_by("section__order", "order", "title"))
    return Response(PageDetailSerializer(page, context={"ordered_pages": ordered}).data)
