from django.contrib import admin
from .models import Evento, SubEvento, Inscricao


admin.site.register(Evento)
admin.site.register(SubEvento)
admin.site.register(Inscricao)