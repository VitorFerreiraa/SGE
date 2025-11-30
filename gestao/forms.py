from django import forms
from django.contrib.auth.forms import UserCreationForm
from eventos.models import Evento, SubEvento
from usuarios.models import Usuario

class EventoForm(forms.ModelForm):
    data_hora_abertura = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}),
    )
    data_hora_final = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}),
    )

    class Meta:
        model = Evento
        fields = ['nome', 'descricao', 'data_hora_abertura', 'data_hora_final', 'status', 'modelo_certificado']

class SubEventoForm(forms.ModelForm):
    data_hora = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        label="Data e Hora"
    )
    class Meta:
        model = SubEvento
        exclude = ['evento_principal']

class AdminUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Usuario
        fields = ('username', 'email','first_name', 'last_name', 'cpf', 'is_staff')
    
class AdminUserChangeForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ('username', 'email','first_name', 'last_name', 'cpf', 'is_active', 'is_staff')