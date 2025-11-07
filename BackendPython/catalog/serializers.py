from rest_framework import serializers
from .models import Product

MAX_IMAGE_MB = 5


def _validate_image(field_name, fileobj):

    if not fileobj:
        return


    max_bytes = MAX_IMAGE_MB * 1024 * 1024
    if getattr(fileobj, "size", 0) and fileobj.size > max_bytes:
        raise serializers.ValidationError(
            {field_name: f"La imagen no puede superar {MAX_IMAGE_MB} MB."}
        )


    ctype = getattr(fileobj, "content_type", "") or ""
    if ctype and not ctype.startswith("image/"):
        raise serializers.ValidationError(
            {field_name: "Archivo inválido: debe ser una imagen (jpg, png, etc.)."}
        )


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "name", "price", "stock", "front", "back"]


    def validate_name(self, value: str):
        value = (value or "").strip()
        if not value:
            raise serializers.ValidationError("El nombre es obligatorio.")
        if len(value) > 150:
            raise serializers.ValidationError("El nombre no puede superar 150 caracteres.")
        return value

    def validate_price(self, value):
        # Decimal válido y no negativo
        if value is None:
            raise serializers.ValidationError("El precio es obligatorio.")
        if value < 0:
            raise serializers.ValidationError("El precio no puede ser negativo.")
        return value

    def validate_stock(self, value):
        if value is None:
            raise serializers.ValidationError("El stock es obligatorio.")
        if value < 0:
            raise serializers.ValidationError("El stock no puede ser negativo.")
        return value



    def validate(self, attrs):

        front = attrs.get("front", None)
        back = attrs.get("back", None)

        try:
            _validate_image("front", front)
            _validate_image("back", back)
        except serializers.ValidationError as e:

            raise e

        return attrs