from django.urls import path
from . import views

app_name = 'sales'

urlpatterns = [
    path('add/', views.create_sale, name='add'),
    path('daily/', views.daily_sales, name='daily'),
]
