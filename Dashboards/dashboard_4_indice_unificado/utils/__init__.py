"""
Pacote de utilitários para o Dashboard do Índice Unificado
Dashboard 4 - Integração e Machine Learning
"""

from .data_loader import (
    carregar_e_processar_dados_unificados,
    filtrar_dados,
    obter_municipio_por_nome,
    obter_municipios_similares,
    obter_top_municipios,
    obter_estatisticas_por_categoria,
    obter_analise_premissas,
    calcular_correlacoes,
    calcular_gap_analysis
)

from .visualizations import (
    criar_grafico_distribuicao_indice,
    criar_grafico_categorias,
    criar_scatter_pca,
    criar_grafico_premissas_media,
    criar_radar_municipio,
    criar_grafico_ranking,
    criar_mapa_calor_premissas,
    criar_boxplot_premissas,
    criar_scatter_matriz_premissas,
    criar_grafico_gap_analysis,
    criar_grafico_evolucao_cluster
)

__all__ = [
    # Data loader
    'carregar_e_processar_dados_unificados',
    'filtrar_dados',
    'obter_municipio_por_nome',
    'obter_municipios_similares',
    'obter_top_municipios',
    'obter_estatisticas_por_categoria',
    'obter_analise_premissas',
    'calcular_correlacoes',
    'calcular_gap_analysis',
    # Visualizations
    'criar_grafico_distribuicao_indice',
    'criar_grafico_categorias',
    'criar_scatter_pca',
    'criar_grafico_premissas_media',
    'criar_radar_municipio',
    'criar_grafico_ranking',
    'criar_mapa_calor_premissas',
    'criar_boxplot_premissas',
    'criar_scatter_matriz_premissas',
    'criar_grafico_gap_analysis',
    'criar_grafico_evolucao_cluster'
]