from django.urls import path
from . import views

app_name = 'stock'

urlpatterns = [
    path('in/add/', views.StockInCreateView.as_view(), name='in_add'),
    path('in/list/', views.StockInListView.as_view(), name='in_list'),
]
