from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from rest_framework.routers import DefaultRouter
from core.views import DonorViewSet, BloodInventoryViewSet, DonationViewSet
import os
from django.views.static import serve

router = DefaultRouter()
router.register(r'donors', DonorViewSet, basename='donor')
router.register(r'inventory', BloodInventoryViewSet, basename='inventory')
router.register(r'donations', DonationViewSet, basename='donation')

FRONTEND_DIR = os.path.join(os.path.dirname(__file__), '..', '..', 'frontend')

def serve_index(request):
    return serve(request, 'index.html', document_root=FRONTEND_DIR)

def serve_file(request, path):
    return serve(request, path, document_root=FRONTEND_DIR)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('', serve_index),
    path('<path:path>', serve_file),
]
