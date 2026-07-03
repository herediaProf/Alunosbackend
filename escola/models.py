from django.db import models


class Curso(models.Model):
    nome = models.CharField(max_length=100)
    duracao_horas = models.IntegerField()

    class Meta:
        db_table = "cursos"
        verbose_name = "Curso"
        verbose_name_plural = "Cursos"

    def __str__(self):
        return self.nome


class Aluno(models.Model):
    nome = models.CharField(max_length=100)
    email = models.CharField(unique=True, max_length=100)
    curso = models.ForeignKey(Curso, on_delete=models.SET_NULL, blank=True, null=True)
    matricula = models.CharField(unique=True, max_length=20)
    criado_em = models.DateTimeField(auto_now_add=True)  # Automatiza a data de criação

    class Meta:
        db_table = "alunos"
        verbose_name = "Aluno"
        verbose_name_plural = "Alunos"

    def __str__(self):
        return self.nome


class MetricasDesempenho(models.Model):
    # Corrigida a referência antiga para 'Aluno' (singular) e ativado o CASCADE
    aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE, related_name="metricas")
    disciplina = models.CharField(max_length=100)
    nota = models.DecimalField(max_digits=5, decimal_places=2)
    frequencia_porcentagem = models.IntegerField()
    data_avaliacao = models.DateField()

    class Meta:
        db_table = "metricas_desempenho"
        verbose_name = "Métrica de Desempenho"
        verbose_name_plural = "Métricas de Desempenho"

    def __str__(self):
        return f"{self.aluno.nome} - {self.disciplina}: {self.nota}"
