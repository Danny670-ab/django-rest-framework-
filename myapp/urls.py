from django.urls import path
from .views import DannylistView

urlpatterns = [
    path('danny/', DannylistView.as_view(), name='danny-list'),
]
