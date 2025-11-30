# gestao/urls.py
from django.urls import path
from . import views

app_name = 'gestao'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    #Eventos
    path('eventos/', views.lista_eventos_gestao, name='lista_eventos_gestao'),
    path('eventos/novo/', views.criar_evento, name='criar_evento'),
    path('eventos/<int:evento_id>/editar/', views.editar_evento, name='editar_evento'),
    path('eventos/<int:evento_id>/excluir/', views.excluir_evento, name='excluir_evento'),
    # Sub-Eventos 
    path('eventos/<int:evento_id>/subeventos/novo/', views.criar_subevento, name='criar_subevento'),
    path('subeventos/<int:subevento_id>/editar/', views.editar_subevento, name='editar_subevento'),
    path('subeventos/<int:subevento_id>/excluir/', views.excluir_subevento, name='excluir_subevento'),
    #Relatórios
    path('relatorios/', views.hub_relatorios, name='hub_relatorios'),
    # CORREÇÃO: Adicionada a barra '/' no final
    path('relatorios/usuarios/', views.relatorio_usuarios, name='relatorio_usuarios'),
    path('relatorios/eventos-subeventos/', views.relatorio_eventos_subeventos, name='relatorio_eventos_subeventos'),
    path('relatorios/inscricoes/', views.selecionar_evento_inscricoes, name='selecionar_evento_inscricoes'),
    path('relatorios/inscricoes/<int:evento_id>/', views.relatorio_inscricoes_evento, name='relatorio_inscricoes_evento'),
    path('relatorios/frequencia/<int:subevento_id>/', views.relatorio_frequencia, name='relatorio_frequencia'),
    #usuários
    path('usuarios/', views.lista_usuarios, name='lista_usuarios'),
    path('usuarios/novo/', views.criar_usuario, name='criar_usuario'),
    path('usuarios/<int:usuario_id>/editar/', views.editar_usuario, name='editar_usuario'),
    path('usuarios/<int:usuario_id>/excluir/', views.excluir_usuario, name='excluir_usuario'),
    #Certificados
    path('certificados/selecionar-evento/', views.selecionar_evento_para_certificados, name='selecionar_evento_certificados'),
    path('certificados/evento/<int:evento_id>/', views.gerenciar_certificados_do_evento, name='gerenciar_certificados_evento'),
    # CORREÇÃO: 'inscricao_id' em vez de 'incricao_id' e ajustado o path
    path('certificados/liberar/<int:inscricao_id>/', views.liberar_certificado, name='liberar_certificado'), 
    path('certificados/liberar-todos/<int:evento_id>/', views.liberar_todos_certificados, name='liberar_todos_certificados'),
    #QR CODE
    path('checkin/', views.painel_checkin, name='painel_checkin'),
    path('api/validar-checkin/', views.api_validar_checkin, name='api_validar_checkin'),
]