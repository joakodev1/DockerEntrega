from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse 

from rest_framework.routers import DefaultRouter
from catalog.views import ProductViewSet

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from django.conf import settings
from django.conf.urls.static import static

router = DefaultRouter()
router.register(r"products", ProductViewSet, basename="product")

def health(request):
    return HttpResponse("ok")

urlpatterns = [
    path("admin/", admin.site.urls),


    path("health/", health),


    path("api/", include(router.urls)),

    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)