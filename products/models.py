from django.db import models
from categoryes.models import Category
# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products"
    )

    description = models.TextField()

    price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_percent = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0.00
    )

    stock = models.IntegerField()

    is_available = models.BooleanField(default=True)
    image = models.URLField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def get_discounted_price(self):
        if self.discount_percent > 0:
            discount_amount = (self.discount_percent / 100) * self.price
            return self.price - discount_amount
        return self.price

    def __str__(self):
        return self.name
