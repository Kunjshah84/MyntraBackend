from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    discounted_price = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = "__all__"

    def get_discounted_price(self, obj):
        return obj.get_discounted_price()