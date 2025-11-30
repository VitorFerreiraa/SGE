from django.urls import path
from django.contrib.auth import views as aut_views
from . import views as usuarios_views

app_name = 'usuarios'

urlpatterns = [
    path('login/', aut_views.LoginView.as_view(template_name='usuarios/login.html'), name='login'),
    path('logout/', aut_views.LogoutView.as_view(), name='logout'),
    path('cadastro/', usuarios_views.cadastro, name='cadastro'),
]