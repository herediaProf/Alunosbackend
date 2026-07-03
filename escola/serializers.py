from rest_framework import serializers
from .models import Aluno, MetricasDesempenho  # Ajustado para MetricasDesempenho


class AlunoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Aluno
        fields = ["id", "nome", "email", "matricula", "criado_em"]


class MetricaDesempenhoSerializer(serializers.ModelSerializer):
    # Traz o status de aprovação calculado pela regra de negócio @property do model
    aprovado = serializers.ReadOnlyField()

    class Meta:
        model = MetricasDesempenho  # Ajustado para apontar para o modelo correto
        fields = [
            "id",
            "aluno",
            "disciplina",
            "nota",
            "frequencia_porcentagem",
            "data_avaliacao",
            "aprovado",
        ]
