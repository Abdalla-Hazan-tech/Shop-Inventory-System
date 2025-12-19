from django.shortcuts import render
from django.db.models import Sum, F
from django.utils import timezone
from datetime import timedelta
from sales.models import Sale, SaleItem
from products.models import Product


def daily_report(request):
    today = timezone.now().date()
    sales = Sale.objects.filter(date__date=today)
    revenue = sales.aggregate(total=Sum('total'))['total'] or 0
    # cost: sum of buying_price * qty (approximate, uses product.buying_price)
    cost = 0
    for s in sales:
        for item in s.items.all():
            cost += item.quantity * (item.product.buying_price or 0)
    profit = revenue - cost
    return render(request, 'reports/daily.html', {'revenue': revenue, 'cost': cost, 'profit': profit, 'sales': sales})


def weekly_report(request):
    today = timezone.now().date()
    week_ago = today - timedelta(days=7)
    sales = Sale.objects.filter(date__date__gte=week_ago)
    revenue = sales.aggregate(total=Sum('total'))['total'] or 0
    return render(request, 'reports/weekly.html', {'revenue': revenue, 'sales': sales})


def monthly_report(request):
    today = timezone.now().date()
    month_ago = today - timedelta(days=30)
    sales = Sale.objects.filter(date__date__gte=month_ago)
    revenue = sales.aggregate(total=Sum('total'))['total'] or 0
    return render(request, 'reports/monthly.html', {'revenue': revenue, 'sales': sales})


def best_selling(request):
    items = SaleItem.objects.values('product__id', 'product__name').annotate(qty=Sum('quantity')).order_by('-qty')[:10]
    return render(request, 'reports/best_selling.html', {'items': items})


def low_stock(request):
    items = Product.objects.filter(stock__lte=F('low_stock_threshold'))
    return render(request, 'reports/low_stock.html', {'items': items})
