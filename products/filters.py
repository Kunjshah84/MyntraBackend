import django_filters
from .models import Product


class ProductFilter(django_filters.FilterSet):

    min_price = django_filters.NumberFilter(field_name="price", lookup_expr="gte")
    max_price = django_filters.NumberFilter(field_name="price", lookup_expr="lte")

    discount = django_filters.BooleanFilter(method="filter_discount")

    class Meta:
        model = Product
        fields = ["category", "is_available"]

    def filter_discount(self, queryset, name, value):
        if value:
            return queryset.filter(discount_percent__gt=0)
        return queryset
