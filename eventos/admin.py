from django.contrib import admin
from .models import Local, Participante, Evento


@admin.register(Local)
class LocalAdmin(admin.ModelAdmin):
    list_display = ('nome', 'endereco', 'capacidade', 'ativo')
    list_filter = ('ativo',)
    search_fields = ('nome', 'endereco')


@admin.register(Participante)
class ParticipanteAdmin(admin.ModelAdmin):
    list_display = ('nome', 'email', 'ativo')
    list_filter = ('ativo',)
    search_fields = ('nome', 'email')


@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'data', 'horario', 'local', 'ativo', 'total_participantes')
    list_filter = ('ativo', 'data', 'local')
    search_fields = ('titulo', 'descricao')
