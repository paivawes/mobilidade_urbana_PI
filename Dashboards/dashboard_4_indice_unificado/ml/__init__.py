"""
Pacote de Machine Learning para o Índice de Acessibilidade Unificado
Dashboard 4 - Combinação das 3 Premissas
"""

from .ml_model import (
    normalizar_scores,
    calcular_indice_unificado,
    aplicar_pca,
    aplicar_kmeans,
    pipeline_ml_completo,
    gerar_recomendacoes,
    obter_estatisticas_cluster,
    PESOS_PREMISSAS,
    CATEGORIAS_INDICE
)

__all__ = [
    'normalizar_scores',
    'calcular_indice_unificado',
    'aplicar_pca',
    'aplicar_kmeans',
    'pipeline_ml_completo',
    'gerar_recomendacoes',
    'obter_estatisticas_cluster',
    'PESOS_PREMISSAS',
    'CATEGORIAS_INDICE'
]