from django.urls import path
from .views import LabListCreateView

urlpatterns = [
    path('labs/', LabListCreateView.as_view(), name='lab-list-create'),
]
