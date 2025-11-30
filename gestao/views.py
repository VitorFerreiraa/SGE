from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.db.models import Count
from eventos.models import Evento, SubEvento, Inscricao
from usuarios.models import Usuario
from certificados.models import Certificado
from .forms import EventoForm, SubEventoForm, AdminUserCreationForm, AdminUserChangeForm
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt
import json


# gestao/views.py

@staff_member_required
def dashboard(request):
    total_eventos = Evento.objects.count()
    total_usuarios = Usuario.objects.count()
    
    # --- NOVA LÓGICA: Foco em Sub-Eventos (Palestras/Atividades) ---
    todos_subeventos = SubEvento.objects.all()
    
    nomes_grafico = []
    dados_grafico = []
    
    for sub in todos_subeventos:
        # Adiciona o nome da palestra (e o evento pai para ficar claro)
        # Ex: "Introdução ao Python (Semana Tech)"
        nome_label = f"{sub.nome} ({sub.evento_principal.nome})"
        nomes_grafico.append(nome_label)
        
        # Conta quantas inscrições possuem este sub-evento marcado
        # A mágica do ManyToMany do Django permite filtrar assim:
        qtd = Inscricao.objects.filter(subeventos=sub).count()
        dados_grafico.append(qtd)

    context = {
        'total_eventos': total_eventos,
        'total_usuarios': total_usuarios,
        'nomes_eventos': nomes_grafico,   # Agora enviamos nomes de SUB-eventos
        'qtde_inscritos': dados_grafico,  # E a quantidade de inscritos neles
    }
    return render(request, 'gestao/dashboard.html', context)

# --- VIEWS PARA GERENCIAR EVENTOS ---

@staff_member_required
def lista_eventos_gestao(request):
    eventos = Evento.objects.all().order_by('-data_hora_abertura')
    return render(request, 'gestao/lista_eventos.html', {'eventos': eventos})

@staff_member_required
def criar_evento(request):
    print("----------- EXECUTANDO A VIEW: criar_evento (EVENTO PRINCIPAL) -----------")
    form = EventoForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Evento criado com sucesso!')
        return redirect('gestao:lista_eventos_gestao')
    return render(request, 'gestao/evento_form.html', {'form': form, 'titulo': 'Criar Novo Evento'})

@staff_member_required
def editar_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    subeventos = evento.subeventos.all().order_by('data_hora')
    form = EventoForm(request.POST or None, instance=evento)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Evento atualizado com sucesso!')
        return redirect('gestao:lista_eventos_gestao')
    context = {
        'form': form,
        'evento': evento,
        'subeventos': subeventos,
        'titulo': f'Editando Evento: {evento.nome}'
    }
    return render(request, 'gestao/evento_form.html', context)

@staff_member_required
def excluir_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    if request.method == 'POST':
        evento.delete()
        messages.success(request, 'Evento excluído com sucesso!')
        return redirect('gestao:lista_eventos_gestao')
    return render(request, 'gestao/evento_confirm_delete.html', {'evento': evento})

# --- VIEWS PARA GERENCIAR SUB-EVENTOS ---

@staff_member_required
def criar_subevento(request, evento_id):
    print(f"----------- EXECUTANDO A VIEW: criar_subevento (PARA O EVENTO ID: {evento_id}) -----------")
    evento = get_object_or_404(Evento, id=evento_id)
    form = SubEventoForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        subevento = form.save(commit=False)
        subevento.evento_principal = evento
        subevento.save()
        messages.success(request, 'Sub-evento criado com sucesso!')
        return redirect('gestao:editar_evento', evento_id=evento.id)
    return render(request, 'gestao/subevento_form.html', {'form': form, 'titulo': f'Adicionar Sub-Evento para: {evento.nome}'})

@staff_member_required
def editar_subevento(request, subevento_id):
    subevento = get_object_or_404(SubEvento, id=subevento_id)
    form = SubEventoForm(request.POST or None, instance=subevento)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Sub-evento atualizado com sucesso!')
        return redirect('gestao:editar_evento', evento_id=subevento.evento_principal.id)
    return render(request, 'gestao/subevento_form.html', {'form': form, 'titulo': f'Editando Sub-Evento: {subevento.nome}'})

@staff_member_required
def excluir_subevento(request, subevento_id):
    subevento = get_object_or_404(SubEvento, id=subevento_id)
    evento_pai_id = subevento.evento_principal.id
    if request.method == 'POST':
        subevento.delete()
        messages.success(request, 'Sub-evento excluído com sucesso!')
        return redirect('gestao:editar_evento', evento_id=evento_pai_id)
    return render(request, 'gestao/subevento_confirm_delete.html', {'subevento': subevento})

# --- VIEWS PARA GERENCIAR USUÁRIOS ---
@staff_member_required
def lista_usuarios(request):
    usuarios = Usuario.objects.all().order_by('first_name')
    return render(request, 'gestao/lista_usuarios.html', {'usuarios': usuarios})

@staff_member_required
def criar_usuario(request):
    form = AdminUserCreationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Usuário criado com sucesso!')
        return redirect('gestao:lista_usuarios')
    return render(request, 'gestao/usuario_form.html', {'form': form, 'titulo': 'Adicionar Novo Usuário'})

@staff_member_required
def editar_usuario(request, usuario_id):
    usuario = get_object_or_404(Usuario, id=usuario_id)
    form = AdminUserChangeForm(request.POST or None, instance=usuario)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Usuário atualizado com sucesso!')
        return redirect('gestao:lista_usuarios')
    return render(request, 'gestao/usuario_form.html', {'form': form, 'titulo': f'Editando Usuário: {usuario.username}'})

@staff_member_required
def excluir_usuario(request, usuario_id):
    usuario = get_object_or_404(Usuario, id=usuario_id)
    if request.method == 'POST':
        usuario.delete()
        messages.success(request, 'Usuário excluído com sucesso!')
        return redirect('gestao:lista_usuarios')
    return render(request, 'gestao/usuario_confirm_delete.html', {'usuario': usuario})

# --- VIEWS PARA RELATÓRIOS E CERTIFICADOS ---
@staff_member_required
def hub_relatorios(request):
    return render(request, 'gestao/hub_relatorios.html')

@staff_member_required
def relatorio_usuarios(request):
    usuarios = Usuario.objects.all().order_by('first_name')
    return render(request, 'gestao/relatorios/relatorio_usuarios.html', {'usuarios': usuarios})

@staff_member_required
def relatorio_eventos_subeventos(request):
    eventos = Evento.objects.prefetch_related('subeventos').all().order_by('data_hora_abertura')
    return render(request, 'gestao/relatorios/relatorio_eventos_subeventos.html', {'eventos': eventos})

@staff_member_required
def selecionar_evento_inscricoes(request):
    eventos = Evento.objects.all().order_by('-data_hora_abertura')
    return render(request, 'gestao/relatorios/selecionar_evento.html', {'eventos': eventos})

@staff_member_required
def relatorio_inscricoes_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    inscricoes = Inscricao.objects.filter(evento=evento).select_related('usuario').prefetch_related('subeventos').order_by('usuario__first_name')
    dados_por_subevento = {}
    for subevento in evento.subeventos.all():
        dados_por_subevento[subevento] = []
    for inscricao in inscricoes:
        for subevento in inscricao.subeventos.all():
            if subevento in dados_por_subevento:
                dados_por_subevento[subevento].append(inscricao.usuario)
    return render(request, 'gestao/relatorios/relatorio_inscricoes_evento.html', {'evento': evento, 'dados_por_subevento': dados_por_subevento})

@staff_member_required
def relatorio_frequencia(request, subevento_id):
    subevento = get_object_or_404(SubEvento, id=subevento_id)
    inscritos = Usuario.objects.filter(inscricao__subeventos=subevento).order_by('first_name', 'last_name')
    return render(request, 'gestao/relatorios/relatorio_frequencia.html', {'subevento': subevento, 'inscritos': inscritos})

@staff_member_required
def selecionar_evento_para_certificados(request):
    eventos = Evento.objects.all().order_by('-data_hora_abertura')
    return render(request, 'gestao/selecionar_evento_certificados.html', {'eventos': eventos})

@staff_member_required
def gerenciar_certificados_do_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    inscricoes = Inscricao.objects.filter(evento=evento).select_related('usuario').order_by('usuario__first_name')
    context = {
        'evento': evento,
        'inscricoes': inscricoes
    }
    return render(request, 'gestao/gerenciar_certificados_evento.html', context)

@staff_member_required
def liberar_certificado(request, inscricao_id):
    if request.method == 'POST':
        inscricao = get_object_or_404(Inscricao, id=inscricao_id)
        certificado, created = Certificado.objects.get_or_create(inscricao=inscricao)
        if created:
            messages.success(request, f'Certificado para {inscricao.usuario.get_full_name()} liberado com sucesso!')
        else:
            messages.info(request, 'Este certificado já havia sido liberado anteriormente.')
        return redirect('gestao:gerenciar_certificados_evento', evento_id=inscricao.evento.id)
    return redirect('gestao:dashboard')

@staff_member_required
def liberar_todos_certificados(request, evento_id):
    if request.method == 'POST':
        evento = get_object_or_404(Evento, id=evento_id)
        inscricoes_sem_certificado = Inscricao.objects.filter(evento=evento, certificado__isnull=True)
        certificados_criados_count = 0
        for inscricao in inscricoes_sem_certificado:
            Certificado.objects.get_or_create(inscricao=inscricao)
            certificados_criados_count += 1
        if certificados_criados_count > 0:
            messages.success(request, f'{certificados_criados_count} certificado(s) foram liberados com sucesso!')
        else:
            messages.info(request, 'Todos os participantes já tinham seus certificados liberados.')
        return redirect('gestao:gerenciar_certificados_evento', evento_id=evento.id)
    return redirect('gestao:dashboard')

@staff_member_required
def painel_checkin(request):
    return render(request, 'gestao/painel_checkin.html')

@csrf_exempt
@staff_member_required
def api_validar_checkin(request):
    if request.method == "POST":
        data = json.loads(request.body)
        token = data.get('token')

        try:
            inscricao = Inscricao.objects.get(token=token)
            if inscricao.credenciado:
                return JsonResponse({'status' : 'warning' , 'message' : f'Usuário {inscricao.usuario.first_name} Já fez checkin anteriormente!'})
            
            inscricao.credenciado = True
            inscricao.data_credenciamento = timezone.now()
            inscricao.save()

            return JsonResponse({
                'status' : 'success',
                'message' : f'Check-in realizado: {inscricao.usuario.first_name} ({inscricao.evento.nome})'
            })
        except Inscricao.DoesNotExist:
            return JsonResponse({'status':'error', 'message':'QR Code Inválido ou Inscrição não encontrada.'})
    return JsonResponse({'status':'error', 'message' : 'Método Inválido'})