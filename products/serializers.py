from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    discounted_price = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = "__all__"
        extra_fields = ["discounted_price"]

    def get_discounted_price(self, obj):
        return obj.get_discounted_price()
