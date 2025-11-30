from django.http import HttpResponse
from django.template.loader import render_to_string
from weasyprint import HTML
from .models import Certificado
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
import uuid 

def gerar_certificado(request, certificado_id):
    # CORREÇÃO:
    # Passamos a CLASSE (Certificado, maiúsculo) para a função de busca
    # e salvamos o resultado na VARIÁVEL (certificado, minúsculo).
    certificado = get_object_or_404(Certificado, id=certificado_id)

    # Medida de segurança
    if request.user != certificado.inscricao.usuario:
        return HttpResponse("Acesso negado.", status=403)
    
    carga_horaria = certificado.inscricao.calcular_carga_horaria_total()
    
    html_string = render_to_string('certificados/certificado_template.html', {
        'certificado': certificado,
        'carga_horaria': carga_horaria
    })
    
    html = HTML(string=html_string, base_url=request.build_absolute_uri())
    pdf = html.write_pdf()
    
    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="certificado_{certificado.id}.pdf"'
    
    return response

def validar_certificado(request):
    codigo = request.GET.get('codigo')
    certificado = None

    if codigo:
        try: 
            uuid.UUID(codigo)
        except ValueError:
            messages.error(request, 'O formato do código de validação é invalido.')
            return redirect('home')
        try:
            certificado = Certificado.objects.get(codigo_validacao = codigo)
            display_name = certificado.inscricao.usuario.get_full_name().strip() or certificado.inscricao.usuario.username
            messages.success(request, f'Certificado válido, emitido para {display_name} em {certificado.data_emissao.strftime("%d/%m/%Y")}.')
        except Certificado.DoesNotExist:
            messages.error(request, 'Código de validação inválido ou não encontrado.')
    return redirect('home')