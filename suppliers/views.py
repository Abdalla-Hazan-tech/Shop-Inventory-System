from django.views import generic
from django.urls import reverse_lazy
from .models import Supplier
from .forms import SupplierForm


class SupplierListView(generic.ListView):
    model = Supplier
    template_name = 'suppliers/supplier_list.html'
    context_object_name = 'suppliers'


class SupplierCreateView(generic.CreateView):
    model = Supplier
    form_class = SupplierForm
    template_name = 'suppliers/supplier_form.html'
    success_url = reverse_lazy('suppliers:list')
