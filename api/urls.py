from django.urls import path
from .views import RouteFuelOptimizer

urlpatterns = [
    path('optimize-route/', RouteFuelOptimizer.as_view(), name='optimize-route'),
]
