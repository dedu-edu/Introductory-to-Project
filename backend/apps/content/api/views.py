from django.db import connection
from django.db.models import Count, Prefetch
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.request import Request
from rest_framework.response import Response

from apps.content.models import Entry, Example, Page, Section
from apps.glossary.models import visible_terms

from .serializers import PageDetailSerializer, SectionDetailSerializer, SectionNavSerializer

PUBLISHED = Page.objects.filter(is_published=True).select_related("section")
# Нийтэлсэн хуудасгүй бүлэг (жишээ нь түр нуусан OOP) цэс, нүүр хуудсанд харагдахгүй.
VISIBLE_SECTIONS = Section.objects.filter(pages__is_published=True).distinct()


@api_view(["GET"])
def health(request: Request) -> Response:
    """GET /api/health — Render-ийн health check: сервер ба өгөгдлийн сан ажиллаж байгаа эсэх."""
    with connection.cursor() as cursor:
        cursor.execute("SELECT 1")
    return Response({"status": "ok"})


@api_view(["GET"])
def nav(request: Request) -> Response:
    """GET /api/nav — зүүн цэсний бүлэг, хуудсууд (FR-02)."""
    sections = VISIBLE_SECTIONS.prefetch_related(Prefetch("pages", queryset=PUBLISHED))
    return Response(SectionNavSerializer(sections, many=True).data)


@api_view(["GET"])
def stats(request: Request) -> Response:
    """GET /api/stats — нүүр хуудасны тоон үзүүлэлт."""
    return Response(
        {
            "entries": Entry.objects.filter(page__is_published=True).count(),
            "topics": VISIBLE_SECTIONS.exclude(slug="getting-started").count(),
            "terms": visible_terms().count(),
            "examples": Example.objects.filter(entry__page__is_published=True).count(),
        }
    )


@api_view(["GET"])
def section_detail(request: Request, section: str) -> Response:
    """GET /api/sections/<section> — бүлгийн тойм ба хуудсууд."""
    obj = get_object_or_404(VISIBLE_SECTIONS, slug=section)
    pages = PUBLISHED.filter(section=obj).annotate(entry_count=Count("entries"))
    return Response(SectionDetailSerializer(obj, context={"pages": pages}).data)


@api_view(["GET"])
def page_detail(request: Request, section: str, slug: str) -> Response:
    """GET /api/pages/<section>/<slug> — хуудас, method, жишээ, нэр томьёо (FR-01, FR-05)."""
    queryset = PUBLISHED.prefetch_related(
        Prefetch("entries", queryset=Entry.objects.prefetch_related("examples")),
        Prefetch("terms", queryset=visible_terms().order_by("term_en")),
    )
    page = get_object_or_404(queryset, section__slug=section, slug=slug)
    ordered = list(PUBLISHED.order_by("section__order", "order", "title"))
    return Response(PageDetailSerializer(page, context={"ordered_pages": ordered}).data)
