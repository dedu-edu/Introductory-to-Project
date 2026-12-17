from django.urls import path

from .views import TermListView

urlpatterns = [path("terms", TermListView.as_view(), name="term-list")]
