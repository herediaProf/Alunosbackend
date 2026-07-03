"""
URL configuration for meu_projeto project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

"""
Configuração de URLs para o ecossistema EduAnalytica (meu_projeto).

As rotas da API REST estão concentradas sob o prefixo 'api/v1/' utilizando
o DefaultRouter do Django REST Framework para automatizar os endpoints.
"""

from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from escola.views import AlunoViewSet, MetricaDesempenhoViewSet

# O Router do DRF cria as rotas padrão de forma automática (GET, POST, PUT, DELETE)
router = DefaultRouter()
router.register(r"alunos", AlunoViewSet)
router.register(r"metricas", MetricaDesempenhoViewSet)

urlpatterns = [
    path("admin/", admin.site.urls),
    # Todas as rotas dos recursos da API começam com api/v1/
    path("api/v1/", include(router.urls)),
]
