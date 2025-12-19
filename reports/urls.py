from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('daily/', views.daily_report, name='daily'),
    path('weekly/', views.weekly_report, name='weekly'),
    path('monthly/', views.monthly_report, name='monthly'),
    path('best-selling/', views.best_selling, name='best_selling'),
    path('low-stock/', views.low_stock, name='low_stock'),
]
