from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib import messages
from .forms import CustomUserCreationForm

def cadastro(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save() # Salva o novo usuário no banco de dados
            login(request, user) # Loga o usuário automaticamente após o cadastro
            messages.success(request, 'Cadastro realizado com sucesso!')
            return redirect('eventos:lista_eventos')
    else:
        form = CustomUserCreationForm()

    context = {'form': form}
    return render(request, 'usuarios/cadastro.html', context)