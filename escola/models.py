# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Alunos(models.Model):
    nome = models.CharField(max_length=100)
    email = models.CharField(unique=True, max_length=100)
    curso = models.ForeignKey('Cursos', models.DO_NOTHING, blank=True, null=True)
    matricula = models.CharField(unique=True, max_length=20)
    criado_em = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'alunos'


class Cursos(models.Model):
    nome = models.CharField(max_length=100)
    duracao_horas = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'cursos'


class MetricasDesempenho(models.Model):
    aluno = models.ForeignKey(Alunos, models.DO_NOTHING, blank=True, null=True)
    disciplina = models.CharField(max_length=100)
    nota = models.DecimalField(max_digits=5, decimal_places=2)
    frequencia_porcentagem = models.IntegerField()
    data_avaliacao = models.DateField()

    class Meta:
        managed = False
        db_table = 'metricas_desempenho'
