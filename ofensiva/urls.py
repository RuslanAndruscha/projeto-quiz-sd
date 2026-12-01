from django.urls import path
from . import views

app_name = 'ofensiva'

urlpatterns = [
    path('', views.minha_ofensiva, name='minha-ofensiva'),
]