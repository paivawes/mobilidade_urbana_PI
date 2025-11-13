"""
Pacote de utilitários para o Dashboard TASM
Dashboard 3 - Qualidade do Transporte Público
"""

from .data_loader import (
    carregar_e_processar_dados,
    obter_municipios_similares,
    filtrar_dados,
    obter_estatisticas_componente,
    obter_distribuicao_categorias,
    obter_correlacao_componentes,
    obter_top_municipios
)

from .visualizations import (
    criar_histograma_tasm,
    criar_grafico_categorias,
    criar_grafico_componentes_barras,
    criar_radar_comparativo,
    criar_grafico_ranking,
    criar_scatter_componentes,
    criar_distribuicao_componente,
    criar_tabela_ranking_componente,
    criar_comparacao_scores,
    criar_analise_confianca
)

__all__ = [
    # Data loader
    'carregar_e_processar_dados',
    'obter_municipios_similares',
    'filtrar_dados',
    'obter_estatisticas_componente',
    'obter_distribuicao_categorias',
    'obter_correlacao_componentes',
    'obter_top_municipios',
    # Visualizations
    'criar_histograma_tasm',
    'criar_grafico_categorias',
    'criar_grafico_componentes_barras',
    'criar_radar_comparativo',
    'criar_grafico_ranking',
    'criar_scatter_componentes',
    'criar_distribuicao_componente',
    'criar_tabela_ranking_componente',
    'criar_comparacao_scores',
    'criar_analise_confianca'
]