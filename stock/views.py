from django.views import generic
from django.urls import reverse_lazy
from .models import StockIn
from .forms import StockInForm


class StockInListView(generic.ListView):
    model = StockIn
    template_name = 'stock/stockin_list.html'
    context_object_name = 'entries'


class StockInCreateView(generic.CreateView):
    model = StockIn
    form_class = StockInForm
    template_name = 'stock/stockin_form.html'
    success_url = reverse_lazy('stock:in_list')
