from rest_framework import viewsets
from .models import Aluno, MetricasDesempenho  # Corrigido para MetricasDesempenho
from .serializers import (
    AlunoSerializer,
    MetricaDesempenhoSerializer,
)  # Corrigido para MetricaDesempenhoSerializer


class AlunoViewSet(viewsets.ModelViewSet):
    """
    Esta ViewSet cria automaticamente as rotas de listagem (GET),
    criação (POST), atualização (PUT/PATCH) e exclusão (DELETE) para Alunos.
    """

    queryset = Aluno.objects.all()
    serializer_class = AlunoSerializer


class MetricaDesempenhoViewSet(viewsets.ModelViewSet):
    """
    Esta ViewSet gerencia os endpoints da API para as Métricas de Desempenho escolar.
    """

    queryset = MetricasDesempenho.objects.all()
    serializer_class = MetricaDesempenhoSerializer
