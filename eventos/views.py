from datetime import date, timedelta

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse

from .models import Evento, Local, Participante




def lista_eventos(request):
    busca = request.GET.get('busca', '')
    eventos = Evento.objects.filter(ativo=True).order_by('data', 'horario')

    if busca:
        eventos = eventos.filter(titulo__icontains=busca)

    hoje = date.today()
    limite_proximos = hoje + timedelta(days=7)

    return render(request, 'eventos/lista_eventos.html', {
        'eventos': eventos,
        'busca': busca,
        'hoje': hoje,
        'limite_proximos': limite_proximos,
    })


def detalhe_evento(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    return render(request, 'eventos/detalhe_evento.html', {'evento': evento})


@login_required
def criar_evento(request):
    if request.method == 'POST':
        titulo = request.POST['titulo']
        descricao = request.POST['descricao']
        data = request.POST['data']
        horario = request.POST['horario']
        local_id = request.POST['local']  # <- IMPORTANTE

        local = Local.objects.get(id=local_id)

        evento = Evento.objects.create(
            titulo=titulo,
            descricao=descricao,
            data=data,
            horario=horario,
            local=local,
            criado_por=request.user,
        )

        return redirect('eventos:detalhe_evento', pk=evento.id)

    locais = Local.objects.filter(ativo=True)
    return render(request, 'eventos/form_evento.html', {'locais': locais})

@login_required
def confirmar_presenca(request, pk):
    evento = get_object_or_404(Evento, pk=pk)

    # Se o usuário já estiver na lista, não adiciona de novo
    if request.user in evento.participantes.all():
        return redirect('eventos:detalhe_evento', pk=pk)

    evento.participantes.add(request.user)
    return redirect('eventos:detalhe_evento', pk=pk)

@login_required
def cancelar_presenca(request, pk):
    evento = get_object_or_404(Evento, pk=pk)

    if request.user in evento.participantes.all():
        evento.participantes.remove(request.user)

    return redirect('eventos:detalhe_evento', pk=pk)

@login_required
def confirmar_presenca(request, pk):
    evento = get_object_or_404(Evento, pk=pk)

    if request.method == 'POST':
        participante_id = request.POST.get('participante')
        participante = get_object_or_404(Participante, pk=participante_id)

        if participante not in evento.participantes.all():
            evento.participantes.add(participante)

        return redirect('eventos:detalhe_evento', pk=pk)

    participantes = Participante.objects.filter(ativo=True)
    return render(request, 'eventos/confirmar_presenca.html', {
        'evento': evento,
        'participantes': participantes
    })



@login_required
def cancelar_presenca(request, pk):
    evento = get_object_or_404(Evento, pk=pk)

    if request.user in evento.participantes.all():
        evento.participantes.remove(request.user)

    return redirect('eventos:detalhe_evento', pk=pk)

