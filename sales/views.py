from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.db import transaction
from .models import Sale, SaleItem
from .forms import SaleForm, SaleItemFormSet
from products.models import Product
from django.contrib.auth.decorators import login_required


@login_required
def create_sale(request):
    if request.method == 'POST':
        form = SaleForm(request.POST)
        formset = SaleItemFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            with transaction.atomic():
                sale = form.save(commit=False)
                sale.cashier = request.user
                sale.save()
                total = 0
                for item_form in formset:
                    if item_form.cleaned_data and not item_form.cleaned_data.get('DELETE', False):
                        item = item_form.save(commit=False)
                        item.sale = sale
                        item.price = item.price or item.product.selling_price
                        item.save()
                        # reduce stock
                        item.product.stock = item.product.stock - item.quantity
                        item.product.save()
                        total += item.quantity * item.price
                sale.total = total
                sale.processed = True
                sale.save()
                return redirect('sales:daily')
    else:
        form = SaleForm()
        formset = SaleItemFormSet()
    return render(request, 'sales/sale_form.html', {'form': form, 'formset': formset})


@login_required
def daily_sales(request):
    today = timezone.now().date()
    sales = Sale.objects.filter(date__date=today).order_by('-date')
    return render(request, 'sales/daily_sales.html', {'sales': sales})
