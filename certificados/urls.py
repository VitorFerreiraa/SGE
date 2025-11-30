from django.urls import path
from . import views

app_name = 'certificados'

urlpatterns = [
    path('gerar/<int:certificado_id>/', views.gerar_certificado, name='gerar_certificado'),
    path('validar/', views.validar_certificado, name ='validar_certificado'),
]