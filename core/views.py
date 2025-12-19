from django.shortcuts import render
from django.db import models
from django.db.utils import OperationalError
from products.models import Product


def dashboard(request):
    """Dashboard view. If database tables aren't created yet (migrations not run),
    catch OperationalError and show dashboard without querying models to avoid server error.
    """
    try:
        if Product.objects.exists():
            low_stock_items = Product.objects.filter(stock__lte=models.F('low_stock_threshold'))
            low_count = low_stock_items.count()
        else:
            low_stock_items = []
            low_count = 0
        db_ready = True
    except OperationalError:
        # Happens when migrations haven't been applied and tables don't exist yet
        low_stock_items = []
        low_count = 0
        db_ready = False

    context = {
        'low_stock_items': low_stock_items,
        'low_count': low_count,
        'db_ready': db_ready,
    }
    return render(request, 'core/dashboard.html', context)
