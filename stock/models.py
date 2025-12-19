from django.db import models
from products.models import Product
from suppliers.models import Supplier


class StockIn(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    supplier = models.ForeignKey(Supplier, on_delete=models.SET_NULL, null=True, blank=True)
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2, help_text='Buying price per unit')
    date = models.DateTimeField(auto_now_add=True)
    note = models.TextField(blank=True, null=True)

    def save(self, *args, **kwargs):
        # increase product stock
        if self.pk is None:
            self.product.stock = (self.product.stock or 0) + self.quantity
            self.product.save()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Stock In: {self.product.name} ({self.quantity})"
