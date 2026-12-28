from rest_framework import serializers
from .models import Category, Shoe, ShoeVariant


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name"]


class ShoeVariantSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShoeVariant
        fields = ["id", "size", "color", "stock"]

class ShoeSerializer(serializers.ModelSerializer):
    variants = ShoeVariantSerializer(many=True, read_only=True)

    class Meta:
        model = Shoe
        fields = ["id", "name", "brand", "category", "price", "is_available", "variants"]