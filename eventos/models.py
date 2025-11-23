from django.db import models
from django.contrib.auth.models import User


class Local(models.Model):
    nome = models.CharField(max_length=100)
    endereco = models.CharField(max_length=200)
    capacidade = models.IntegerField()
    ativo = models.BooleanField(default=True)

    def __str__(self):
        return self.nome


class Participante(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    ativo = models.BooleanField(default=True)

    def __str__(self):
        return self.nome


class Evento(models.Model):
    titulo = models.CharField(max_length=150)
    descricao = models.TextField()
    data = models.DateField()
    horario = models.TimeField()
    local = models.ForeignKey(Local, on_delete=models.PROTECT, related_name='eventos')

    participantes = models.ManyToManyField('Participante', blank=True, related_name='eventos')

    criado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    ativo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.titulo} - {self.data}"

    @property
    def total_participantes(self):
        return self.participantes.count()
