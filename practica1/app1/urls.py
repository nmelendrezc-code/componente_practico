from django.urls import path
from . import views

urlpatterns = [
    path('', views.analizador, name='analizador'),
]
