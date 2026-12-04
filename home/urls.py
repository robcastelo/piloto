from django.contrib import admin
from django.urls import path
from django.urls import path, include
from . import views

urlpatterns = [    
    path('', views.index, name='index'),
    path('sobre/', views.sobre, name='sobre'),
    path('contato/', views.contato, name='contato'),
    path('ajuda/', views.ajuda, name='ajuda'),
    path('exibir_item/<int:id>/', views.exibir_item, name='exibir_item'),
    path('perfil/<str:usuario>/', views.perfil, name='perfil'),
    path('dia_semana/<int:numero>/', views.dia_semana, name='dia_semana'),
]
