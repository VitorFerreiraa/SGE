import uuid
from django.db import models


class ModeloCertificado(models.Model):
    nome = models.CharField(max_length=150)
    imagem_fundo = models.ImageField(upload_to='certificados/')

  
    def __str__(self):
        return self.nome

class Certificado(models.Model):
    codigo_validacao = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    inscricao = models.OneToOneField('eventos.Inscricao', on_delete=models.CASCADE)
    data_emissao = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        display_name = self.inscricao.usuario.get_full_name().strip() or self.inscricao.usuario.username
        return f"Certificado para {display_name} no evento {self.inscricao.evento.nome}"