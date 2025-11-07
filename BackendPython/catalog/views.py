from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated, SAFE_METHODS
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.exceptions import ValidationError

from .models import Product
from .serializers import ProductSerializer

import logging
logger = logging.getLogger("catalog")


class ProductViewSet(viewsets.ModelViewSet):
    """
    /api/products/         GET lista pública; POST requiere JWT
    /api/products/<id>/    GET detalle público; PUT/PATCH/DELETE requieren JWT
    Soporta:
      - búsqueda:   ?search=remera
      - orden:      ?ordering=price   o  ?ordering=-price
    """
    queryset = Product.objects.all().order_by("id")
    serializer_class = ProductSerializer

    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ["name"]        
    ordering_fields = ["id", "price", "name"] 

    def get_permissions(self):
        if self.request.method in SAFE_METHODS:
            return [AllowAny()]
        return [IsAuthenticated()]


    def perform_create(self, serializer):
        try:
            product = serializer.save()
            logger.info(
                f"Producto creado: id={product.id} name={product.name} price={product.price}"
            )
        except ValidationError as e:
            logger.warning(f"Validación al crear producto: {e.detail}")
            raise

    def perform_update(self, serializer):
        try:
            product = serializer.save()
            logger.info(
                f"Producto actualizado: id={product.id} name={product.name} price={product.price}"
            )
        except ValidationError as e:
            logger.warning(f"Validación al actualizar producto: {e.detail}")
            raise

    def perform_destroy(self, instance):
        pid, pname = instance.id, instance.name
        instance.delete()
        logger.info(f"Producto eliminado: id={pid} name={pname}")