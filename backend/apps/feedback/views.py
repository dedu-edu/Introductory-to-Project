from rest_framework.generics import CreateAPIView
from rest_framework.throttling import ScopedRateThrottle

from .serializers import ReportSerializer


class ReportCreateView(CreateAPIView):
    """POST /api/reports — алдааны мэдэгдэл илгээх. Нэг хаягаас цагт 10 удаа."""

    serializer_class = ReportSerializer
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "reports"
