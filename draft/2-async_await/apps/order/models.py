from django.db import models
from apps.product.models import Product


# Create your models here.
class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    async def save_async(self, *args, **kwargs):
        self.total_price = self.product.price * self.quantity
        await self.asave(*args, **kwargs)
