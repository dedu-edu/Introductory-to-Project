from rest_framework.generics import ListAPIView

from .models import visible_terms
from .serializers import TermSerializer


class TermListView(ListAPIView):
    """GET /api/terms — нэр томьёоны толь, цагаан толгойн дарааллаар (FR-04)."""

    serializer_class = TermSerializer
    pagination_class = None

    def get_queryset(self):
        return visible_terms().prefetch_related("see_also__pages", "pages__section")
