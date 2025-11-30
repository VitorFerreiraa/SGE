from django.db import models
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):
    cpf = models.CharField(max_length=14, unique=True, null=True, blank=True)
    email = models.EmailField(unique=True, verbose_name='e-mail') 

    def __str__(self):
        return self.get_full_name().strip() or self.username
