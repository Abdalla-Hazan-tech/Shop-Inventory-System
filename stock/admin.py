from django.contrib import admin
from .models import StockIn


@admin.register(StockIn)
class StockInAdmin(admin.ModelAdmin):
    list_display = ('id', 'product', 'supplier', 'quantity', 'date')
