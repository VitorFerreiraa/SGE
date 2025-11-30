from django.db import models
from django.conf import settings #Consultando o usuário
import uuid 


class Evento(models.Model):
    STATUS_CHOICE = (
        ('ATIVO', 'Ativo'),
        ('INATIVO', 'Inativo'),
    )
    nome = models.CharField(max_length=200)
    descricao = models.TextField()
    data_hora_abertura = models.DateTimeField()
    data_hora_final = models.DateTimeField()
    status = models.CharField(max_length=7, choices= STATUS_CHOICE, default='ATIVO')
    modelo_certificado = models.ForeignKey('certificados.ModeloCertificado', on_delete=models.SET_NULL, null= True, verbose_name='Modelo de Certificado')

    def __str__(self):
        return self.nome
    
class SubEvento(models.Model):
    STATUS_CHOICE = (
    ('ATIVO', 'Ativo'),
    ('INATIVO', 'Inativo'),
    )
    
    evento_principal = models.ForeignKey(Evento, on_delete=models.CASCADE, related_name='subeventos')
    nome = models.CharField(max_length=255)
    descricao = models.TextField()
    data_hora = models.DateTimeField()
    carga_horaria = models.IntegerField(help_text="Carga horária em horas")
    status = models.CharField(max_length=7, choices= STATUS_CHOICE, default='ATIVO')

    def __str__(self):
        return f"{self.nome} ({self.evento_principal.nome})"
        
# Substitua sua classe Inscricao por esta:

class Inscricao(models.Model):
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    evento = models.ForeignKey(Evento, on_delete=models.CASCADE)
    subeventos = models.ManyToManyField(SubEvento, blank=True)
    data_inscricao = models.DateTimeField(auto_now_add=True)

    #Token para check-in
    token = models.UUIDField(default=uuid.uuid4, editable= False, unique = True)
    credenciado = models.BooleanField(default=False)
    data_credenciamento = (models.DateTimeField(null=True, blank=True))

    def calcular_carga_horaria_total(self):
        # CORREÇÃO: Adicionada a aspa simples que faltava
        carga_total = self.subeventos.aggregate(total=models.Sum('carga_horaria'))['total']
        return carga_total or 0

    class Meta:
        # Garante que um usuário só pode se inscrever uma vez no mesmo evento principal
        unique_together = ('usuario', 'evento')

    def __str__(self):
        # CORREÇÃO: Usando a variável display_name que já tínhamos
        display_name = self.usuario.get_full_name().strip() or self.usuario.username
        # CORREÇÃO: Usando a variável e corrigindo a grafia de "Inscrição"
        return f"Inscrição de {display_name} em {self.evento.nome}"
