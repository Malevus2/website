from django.urls import path
from notas.views import index,dashboard

urlpatterns = [
    path('', index,name='index'),
    path('notas/dashboard',dashboard,name='dash'),
]