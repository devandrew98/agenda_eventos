from django.urls import path
from . import views

app_name = 'eventos'

urlpatterns = [
    path('', views.lista_eventos, name='lista_eventos'),
    path('evento/<int:pk>/', views.detalhe_evento, name='detalhe_evento'),
    path('evento/<int:pk>/confirmar/', views.confirmar_presenca, name='confirmar_presenca'),
    path('evento/<int:pk>/cancelar/', views.cancelar_presenca, name='cancelar_presenca'),
    path('novo/', views.criar_evento, name='criar_evento'),
]
