from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Evento, Inscricao, SubEvento
from django.http import HttpResponse
import qrcode
from io import BytesIO


def home(request):
    return render(request, 'eventos/home.html')

def lista_eventos(request):
    eventos_ativos = Evento.objects.filter(status='ATIVO').order_by('-data_hora_abertura')
    context = {
        'eventos': eventos_ativos,
    }
    return render(request, 'eventos/lista_eventos.html', context)

@login_required
def detalhe_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id, status='ATIVO')
    
    # --- NOVA LÓGICA ADICIONADA AQUI ---
    # Primeiro, buscamos os sub-eventos nos quais o usuário já está inscrito
    subeventos_inscritos_ids = []
    # Tenta encontrar uma inscrição do usuário para este evento principal
    inscricao_usuario = Inscricao.objects.filter(usuario=request.user, evento=evento).first()
    if inscricao_usuario:
        # Se a inscrição existir, pega os IDs dos sub-eventos associados a ela
        subeventos_inscritos_ids = inscricao_usuario.subeventos.values_list('id', flat=True)
    # --- FIM DA NOVA LÓGICA ---

    if request.method == "POST":
        subeventos_selecionados_ids = request.POST.getlist('subevento_id')
        
        # --- Bloco de Validação de Conflito ---
        if subeventos_selecionados_ids:
            subeventos_selecionados = SubEvento.objects.filter(id__in=subeventos_selecionados_ids)
            horarios_visto = set()
            for subevento in subeventos_selecionados:
                if subevento.data_hora in horarios_visto:
                    messages.error(
                        request, 
                        f'Conflito de horário! Você selecionou duas ou mais atividades que ocorrem no mesmo dia e hora: {subevento.data_hora.strftime("%d/%m/%Y às %H:%M")}.'
                    )
                    # Recarrega a página de detalhes em caso de erro
                    context = {
                        'evento': evento,
                        'subeventos': evento.subeventos.filter(status='ATIVO').order_by('data_hora'),
                        # Adicionamos a lista aqui também, para que a página recarregada mantenha os checkboxes corretos
                        'subeventos_inscritos_ids': list(subeventos_inscritos_ids),
                    }
                    return render(request, 'eventos/detalhe_evento.html', context)
                horarios_visto.add(subevento.data_hora)
        
        # --- Bloco de Inscrição ---
        inscricao, created = Inscricao.objects.get_or_create(
            usuario=request.user,
            evento=evento
        )
        # Usar .set() é a forma mais segura de atualizar uma lista de seleção.
        # Ele remove as antigas e adiciona as novas seleções de uma só vez.
        inscricao.subeventos.set(subeventos_selecionados_ids)
        
        messages.success(request, f'Inscrição no evento "{evento.nome}" atualizada com sucesso!')
        return redirect('eventos:lista_eventos')
    
    # --- Lógica para GET (quando a página é carregada pela primeira vez) ---
    subeventos_ativos = evento.subeventos.filter(status='ATIVO').order_by('data_hora')
    context = {
        'evento': evento,
        'subeventos': subeventos_ativos,
        # Passamos a lista de IDs para o template
        'subeventos_inscritos_ids': list(subeventos_inscritos_ids), 
    }
    return render(request, 'eventos/detalhe_evento.html', context)

@login_required
def minhas_inscricoes(request):
    inscricoes = Inscricao.objects.filter(usuario=request.user).prefetch_related('subeventos').order_by('-evento__data_hora_abertura')
    
    context = {
        'inscricoes': inscricoes,
    }
    return render(request, 'eventos/minhas_inscricoes.html', context)

@login_required
def gerar_qrcode_inscricao(request, inscricao_id):
    inscricao = get_object_or_404(Inscricao, id=inscricao_id)

    if request.user != inscricao.usuario and not request.user.is_staff:
        return HttpResponse("Acesso Negado", status=403)
    
    qr_content = str(inscricao.token)

    img = qrcode.make(qr_content)
    buffer = BytesIO()
    img.save(buffer, format="PNG")

    return HttpResponse(buffer.getvalue(), content_type = "image/png")