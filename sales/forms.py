from django import forms
from .models import Sale, SaleItem
from products.models import Product


class SaleItemForm(forms.ModelForm):
    class Meta:
        model = SaleItem
        fields = ['product', 'quantity', 'price']


SaleItemFormSet = forms.inlineformset_factory(Sale, SaleItem, form=SaleItemForm, extra=1, can_delete=True)


class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = []
