from rest_framework.generics import ListAPIView

from .models import Term
from .serializers import TermSerializer


class TermListView(ListAPIView):
    """GET /api/terms — нэр томьёоны толь, цагаан толгойн дарааллаар (FR-04)."""

    serializer_class = TermSerializer
    pagination_class = None
    queryset = Term.objects.prefetch_related("see_also", "pages__section")
