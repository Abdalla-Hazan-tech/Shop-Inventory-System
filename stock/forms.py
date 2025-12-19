from django import forms
from .models import StockIn


class StockInForm(forms.ModelForm):
    class Meta:
        model = StockIn
        fields = ['product', 'supplier', 'quantity', 'price', 'note']
