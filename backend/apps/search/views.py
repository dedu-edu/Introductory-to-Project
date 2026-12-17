from rest_framework.decorators import api_view
from rest_framework.request import Request
from rest_framework.response import Response

from .services import MIN_QUERY_LENGTH, search


@api_view(["GET"])
def search_view(request: Request) -> Response:
    """GET /api/search?q=<үг> — 2-оос доошгүй тэмдэгт."""
    query = request.query_params.get("q", "").strip()[:100]
    if len(query) < MIN_QUERY_LENGTH:
        return Response({"query": query, "count": 0, "results": [], "detail": "2-оос доошгүй тэмдэгт бичнэ үү."})
    results = [hit.as_dict() for hit in search(query)]
    return Response({"query": query, "count": len(results), "results": results})
