"""
Dashboard 2 - Mobilidade e Deslocamento nas Cidades
Análise do Índice de Acessibilidade ao Deslocamento Urbano (UDAI)
Estado de São Paulo - 644 Municípios
"""

import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path

# Importar funções dos módulos utils
from utils.data_loader import (
    carregar_dados,
    processar_dados,
    obter_estatisticas_gerais,
    filtrar_dados,
    buscar_municipio,
    obter_municipios_similares
)

from utils.visualizations import (
    criar_mapa_udai,
    criar_histograma_udai,
    criar_grafico_componentes_barras,
    criar_radar_comparativo,
    criar_grafico_ranking,
    criar_boxplot_comparacao,
    criar_scatter_componentes,
    criar_distribuicao_componente,
    criar_tabela_ranking_componente,
    criar_mapa_calor_categorias,
    CORES_CATEGORIAS
)


# Configuração da página
st.set_page_config(
    page_title="Dashboard UDAI - Mobilidade e Deslocamento",
    page_icon="🚌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilo CSS customizado
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1976d2;
        text-align: center;
        padding: 1rem 0;
    }
    .metric-card {
        background-color: #f5f5f5;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1976d2;
    }
    .category-badge {
        padding: 0.25rem 0.75rem;
        border-radius: 1rem;
        font-weight: bold;
        color: white;
    }
    </style>
""", unsafe_allow_html=True)


@st.cache_data
def carregar_e_processar_dados():
    """
    Carrega e processa os dados do UDAI
    Usa cache para melhorar performance
    """
    df = carregar_dados()
    df_processed = processar_dados(df)
    return df_processed


def main():
    """Função principal do dashboard"""
    
    # Título principal
    st.markdown('<h1 class="main-header">🚌 Mobilidade e Deslocamento nas Cidades</h1>', 
                unsafe_allow_html=True)
    st.markdown("### Índice de Acessibilidade ao Deslocamento Urbano (UDAI) - Estado de São Paulo")
    st.markdown("---")
    
    # Carregar dados
    try:
        df = carregar_e_processar_dados()
    except Exception as e:
        st.error(f"Erro ao carregar dados: {e}")
        st.stop()
    
    # Sidebar com filtros
    st.sidebar.title("🔍 Filtros")
    st.sidebar.markdown("---")
    
    # Filtro por categoria
    st.sidebar.subheader("Categoria de Acessibilidade")
    todas_categorias = df['accessibility_category'].unique().tolist()
    categorias_pt = {
        'Very Low': 'Muito Baixa',
        'Low': 'Baixa',
        'Medium': 'Média',
        'High': 'Alta',
        'Very High': 'Muito Alta'
    }
    
    opcoes_categorias = [categorias_pt.get(cat, cat) for cat in todas_categorias]
    categorias_selecionadas_pt = st.sidebar.multiselect(
        "Selecione as categorias:",
        options=opcoes_categorias,
        default=opcoes_categorias
    )
    
    # Converter de volta para inglês
    categorias_selecionadas = [
        k for k, v in categorias_pt.items() if v in categorias_selecionadas_pt
    ]
    
    # Filtro por status metropolitano
    st.sidebar.subheader("Status Metropolitano")
    filtro_metropolitano = st.sidebar.radio(
        "Tipo de município:",
        options=["Todos", "Apenas Metropolitanos", "Apenas Não-Metropolitanos"]
    )
    
    metropolitano_value = None
    if filtro_metropolitano == "Apenas Metropolitanos":
        metropolitano_value = True
    elif filtro_metropolitano == "Apenas Não-Metropolitanos":
        metropolitano_value = False
    
    # Filtro por presença de ferrovia
    st.sidebar.subheader("Transporte Ferroviário")
    filtro_ferrovia = st.sidebar.radio(
        "Ferrovia:",
        options=["Todos", "Apenas com Ferrovia", "Apenas sem Ferrovia"]
    )
    
    ferrovia_value = None
    if filtro_ferrovia == "Apenas com Ferrovia":
        ferrovia_value = True
    elif filtro_ferrovia == "Apenas sem Ferrovia":
        ferrovia_value = False
    
    # Filtro por status costeiro
    st.sidebar.subheader("Localização")
    filtro_costeiro = st.sidebar.radio(
        "Região:",
        options=["Todos", "Apenas Costeiros", "Apenas Interior"]
    )
    
    costeiro_value = None
    if filtro_costeiro == "Apenas Costeiros":
        costeiro_value = True
    elif filtro_costeiro == "Apenas Interior":
        costeiro_value = False
    
    # Aplicar filtros
    df_filtered = filtrar_dados(
        df,
        categorias=categorias_selecionadas,
        metropolitano=metropolitano_value,
        ferrovia=ferrovia_value,
        costeiro=costeiro_value
    )
    
    # Informações na sidebar
    st.sidebar.markdown("---")
    st.sidebar.info(f"📊 **{len(df_filtered)}** municípios selecionados de **{len(df)}** totais")
    
    # Calcular estatísticas para dados filtrados e completos
    stats_filtered = obter_estatisticas_gerais(df_filtered)
    stats_completo = obter_estatisticas_gerais(df)
    
    # Médias estaduais dos componentes
    media_estadual = {
        'rail_score': df['rail_score'].mean(),
        'bus_score': df['bus_score'].mean(),
        'special_transport_score': df['special_transport_score'].mean(),
        'infrastructure_score': df['infrastructure_score'].mean()
    }
    
    # Criar abas
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📍 Visão Geral",
        "🔍 Análise por Município",
        "🏆 Rankings",
        "🗺️ Análise Regional",
        "📊 Análise de Componentes"
    ])
    
    # ==================== ABA 1: VISÃO GERAL ====================
    with tab1:
        st.header("📍 Visão Geral da Acessibilidade ao Deslocamento")
        
        # Métricas principais
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                label="📊 Média UDAI",
                value=f"{stats_filtered['media_udai']:.2f}",
                delta=f"{stats_filtered['media_udai'] - stats_completo['media_udai']:.2f} vs estado",
                help="Pontuação média UDAI (0-10)"
            )
        
        with col2:
            st.metric(
                label="🏙️ Total de Municípios",
                value=f"{stats_filtered['total_municipios']}",
                delta=f"{stats_filtered['total_municipios'] - stats_completo['total_municipios']} vs estado"
            )
        
        with col3:
            st.metric(
                label="🚆 Com Ferrovia",
                value=f"{stats_filtered['municipios_com_ferrovia']}",
                delta=f"{stats_filtered['municipios_com_ferrovia'] - stats_completo['municipios_com_ferrovia']} vs estado"
            )
        
        with col4:
            st.metric(
                label="🌆 Metropolitanos",
                value=f"{stats_filtered['municipios_metropolitanos']}",
                delta=f"{stats_filtered['municipios_metropolitanos'] - stats_completo['municipios_metropolitanos']} vs estado"
            )
        
        st.markdown("---")
        
        # Gráficos principais
        col_esq, col_dir = st.columns([1, 1])
        
        with col_esq:
            st.subheader("📊 Distribuição de Pontuações")
            fig_hist = criar_histograma_udai(df_filtered)
            st.plotly_chart(fig_hist, use_container_width=True)
        
        with col_dir:
            st.subheader("🎯 Municípios por Categoria")
            fig_categorias = criar_mapa_calor_categorias(df_filtered)
            st.plotly_chart(fig_categorias, use_container_width=True)
        
        # Tabela de distribuição por categoria
        st.subheader("📋 Detalhamento por Categoria")
        
        categoria_stats = []
        for cat in ['Muito Baixa', 'Baixa', 'Média', 'Alta', 'Muito Alta']:
            if cat in df_filtered['categoria_pt'].values:
                df_cat = df_filtered[df_filtered['categoria_pt'] == cat]
                categoria_stats.append({
                    'Categoria': cat,
                    'Quantidade': len(df_cat),
                    'Percentual': f"{len(df_cat) / len(df_filtered) * 100:.1f}%",
                    'UDAI Médio': f"{df_cat['udai_score'].mean():.2f}",
                    'UDAI Mín': f"{df_cat['udai_score'].min():.2f}",
                    'UDAI Máx': f"{df_cat['udai_score'].max():.2f}"
                })
        
        if categoria_stats:
            df_cat_table = pd.DataFrame(categoria_stats)
            
            # Aplicar cores nas linhas
            def highlight_categoria(row):
                cat = row['Categoria']
                cor = CORES_CATEGORIAS.get(cat, '#ffffff')
                return [f'background-color: {cor}; color: white' for _ in row]
            
            st.dataframe(
                df_cat_table.style.apply(highlight_categoria, axis=1),
                use_container_width=True,
                hide_index=True
            )
    
    # ==================== ABA 2: ANÁLISE POR MUNICÍPIO ====================
    with tab2:
        st.header("🔍 Análise Detalhada por Município")
        
        # Busca de município
        st.subheader("Selecione um Município")
        municipios_lista = sorted(df_filtered['municipality'].unique().tolist())
        municipio_selecionado = st.selectbox(
            "Digite ou selecione o nome do município:",
            options=municipios_lista,
            index=0
        )
        
        # Buscar dados do município
        municipio_data = buscar_municipio(df, municipio_selecionado)
        
        if municipio_data is not None:
            st.markdown("---")
            
            # Ficha do município
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.markdown("### 📍 Município")
                st.markdown(f"**{municipio_data['municipality']}**")
            
            with col2:
                st.markdown("### 📊 Pontuação UDAI")
                cor_cat = CORES_CATEGORIAS.get(municipio_data['accessibility_category'], '#cccccc')
                st.markdown(
                    f"<h2 style='color: {cor_cat};'>{municipio_data['udai_score']:.2f}</h2>",
                    unsafe_allow_html=True
                )
            
            with col3:
                st.markdown("### 🏆 Ranking")
                st.markdown(f"**{municipio_data['udai_rank']}º** de {len(df)}")
                st.markdown(f"Top {municipio_data.get('percentil', 0):.1f}%")
            
            with col4:
                st.markdown("### 🎯 Categoria")
                categoria_pt = municipio_data.get('categoria_pt', municipio_data['accessibility_category'])
                cor = CORES_CATEGORIAS.get(municipio_data['accessibility_category'], '#cccccc')
                st.markdown(
                    f"<span class='category-badge' style='background-color: {cor};'>{categoria_pt}</span>",
                    unsafe_allow_html=True
                )
            
            # Características do município
            st.markdown("---")
            st.subheader("🏙️ Características")
            
            caracteristicas = []
            if municipio_data['is_metropolitan']:
                caracteristicas.append("🌆 Metropolitano")
            if municipio_data['has_rail_transport']:
                caracteristicas.append("🚆 Possui Ferrovia")
            if municipio_data['is_coastal']:
                caracteristicas.append("🌊 Costeiro")
            
            if caracteristicas:
                st.markdown(" • ".join(caracteristicas))
            else:
                st.markdown("Município do interior sem transporte ferroviário")
            
            st.markdown("---")
            
            # Gráficos do município
            col_graficos1, col_graficos2 = st.columns(2)
            
            with col_graficos1:
                st.subheader("📊 Componentes UDAI")
                fig_barras = criar_grafico_componentes_barras(municipio_data, media_estadual)
                st.plotly_chart(fig_barras, use_container_width=True)
            
            with col_graficos2:
                st.subheader("🎯 Comparação com Média")
                fig_radar = criar_radar_comparativo(municipio_data, media_estadual)
                st.plotly_chart(fig_radar, use_container_width=True)
            
            # Municípios similares
            st.markdown("---")
            st.subheader("🔗 Municípios Similares")
            st.markdown("_Municípios com pontuação UDAI próxima:_")
            
            similares = obter_municipios_similares(df, municipio_data, n=10)
            
            if not similares.empty:
                similares_display = similares.copy()
                similares_display.columns = ['Município', 'UDAI', 'Categoria']
                similares_display.insert(0, 'Rank', range(1, len(similares_display) + 1))
                
                st.dataframe(
                    similares_display,
                    use_container_width=True,
                    hide_index=True
                )
        else:
            st.warning("Município não encontrado nos dados filtrados.")
    
    # ==================== ABA 3: RANKINGS ====================
    with tab3:
        st.header("🏆 Rankings de Acessibilidade")
        
        # Top 20 melhores
        st.subheader("⭐ Top 20 Municípios com Melhor UDAI")
        
        col_top_grafico, col_top_tabela = st.columns([2, 1])
        
        with col_top_grafico:
            fig_top = criar_grafico_ranking(df_filtered, n=20, ascending=False)
            st.plotly_chart(fig_top, use_container_width=True)
        
        with col_top_tabela:
            top_20 = df_filtered.nlargest(20, 'udai_score')[
                ['municipality', 'udai_score', 'categoria_pt']
            ].copy()
            top_20.columns = ['Município', 'UDAI', 'Categoria']
            top_20.insert(0, 'Pos', range(1, len(top_20) + 1))
            
            st.dataframe(
                top_20,
                use_container_width=True,
                hide_index=True
            )
        
        st.markdown("---")
        
        # Bottom 20 piores
        st.subheader("⚠️ Bottom 20 Municípios em Situação Crítica")
        
        col_bottom_grafico, col_bottom_tabela = st.columns([2, 1])
        
        with col_bottom_grafico:
            fig_bottom = criar_grafico_ranking(df_filtered, n=20, ascending=True)
            st.plotly_chart(fig_bottom, use_container_width=True)
        
        with col_bottom_tabela:
            bottom_20 = df_filtered.nsmallest(20, 'udai_score')[
                ['municipality', 'udai_score', 'categoria_pt']
            ].copy()
            bottom_20.columns = ['Município', 'UDAI', 'Categoria']
            bottom_20.insert(0, 'Pos', range(len(df_filtered) - 19, len(df_filtered) + 1))
            
            st.dataframe(
                bottom_20,
                use_container_width=True,
                hide_index=True
            )
        
        st.markdown("---")
        
        # Rankings por componente
        st.subheader("📊 Top 5 por Componente")
        
        comp_col1, comp_col2, comp_col3, comp_col4 = st.columns(4)
        
        componentes = [
            ('rail_score', 'Ferrovia', comp_col1),
            ('bus_score', 'Ônibus', comp_col2),
            ('special_transport_score', 'Transp. Especial', comp_col3),
            ('infrastructure_score', 'Infraestrutura', comp_col4)
        ]
        
        for comp_col, comp_nome, col in componentes:
            with col:
                st.markdown(f"**🏅 {comp_nome}**")
                tabela_comp = criar_tabela_ranking_componente(
                    df_filtered, comp_col, comp_nome, n=5
                )
                st.dataframe(
                    tabela_comp,
                    use_container_width=True,
                    hide_index=True
                )
    
    # ==================== ABA 4: ANÁLISE REGIONAL ====================
    with tab4:
        st.header("🗺️ Análise Regional e Comparativa")
        
        # Análise Metropolitano vs Não-Metropolitano
        st.subheader("🌆 Metropolitanos vs Interior")
        
        col_metro1, col_metro2 = st.columns(2)
        
        with col_metro1:
            fig_metro_box = criar_boxplot_comparacao(
                df_filtered,
                'is_metropolitan',
                grupo_labels={0: 'Interior', 1: 'Metropolitano'}
            )
            st.plotly_chart(fig_metro_box, use_container_width=True)
        
        with col_metro2:
            # Estatísticas comparativas
            st.markdown("#### 📊 Estatísticas Comparativas")
            
            df_metro = df_filtered[df_filtered['is_metropolitan'] == 1]
            df_nao_metro = df_filtered[df_filtered['is_metropolitan'] == 0]
            
            comp_data = {
                'Métrica': ['Média UDAI', 'Mediana UDAI', 'Total'],
                'Metropolitanos': [
                    f"{df_metro['udai_score'].mean():.2f}" if len(df_metro) > 0 else "N/A",
                    f"{df_metro['udai_score'].median():.2f}" if len(df_metro) > 0 else "N/A",
                    len(df_metro)
                ],
                'Interior': [
                    f"{df_nao_metro['udai_score'].mean():.2f}" if len(df_nao_metro) > 0 else "N/A",
                    f"{df_nao_metro['udai_score'].median():.2f}" if len(df_nao_metro) > 0 else "N/A",
                    len(df_nao_metro)
                ]
            }
            st.table(pd.DataFrame(comp_data))
        
        st.markdown("---")
        
        # Análise Com/Sem Ferrovia
        st.subheader("🚆 Com Ferrovia vs Sem Ferrovia")
        
        col_ferro1, col_ferro2 = st.columns(2)
        
        with col_ferro1:
            fig_ferro_box = criar_boxplot_comparacao(
                df_filtered,
                'has_rail_transport',
                grupo_labels={0: 'Sem Ferrovia', 1: 'Com Ferrovia'}
            )
            st.plotly_chart(fig_ferro_box, use_container_width=True)
        
        with col_ferro2:
            st.markdown("#### 📊 Estatísticas Comparativas")
            
            df_com_ferro = df_filtered[df_filtered['has_rail_transport'] == 1]
            df_sem_ferro = df_filtered[df_filtered['has_rail_transport'] == 0]
            
            ferro_data = {
                'Métrica': ['Média UDAI', 'Mediana UDAI', 'Total'],
                'Com Ferrovia': [
                    f"{df_com_ferro['udai_score'].mean():.2f}" if len(df_com_ferro) > 0 else "N/A",
                    f"{df_com_ferro['udai_score'].median():.2f}" if len(df_com_ferro) > 0 else "N/A",
                    len(df_com_ferro)
                ],
                'Sem Ferrovia': [
                    f"{df_sem_ferro['udai_score'].mean():.2f}" if len(df_sem_ferro) > 0 else "N/A",
                    f"{df_sem_ferro['udai_score'].median():.2f}" if len(df_sem_ferro) > 0 else "N/A",
                    len(df_sem_ferro)
                ]
            }
            st.table(pd.DataFrame(ferro_data))
        
        st.markdown("---")
        
        # Análise Costeiro vs Interior
        st.subheader("🌊 Costeiros vs Interior")
        
        col_cost1, col_cost2 = st.columns(2)
        
        with col_cost1:
            fig_cost_box = criar_boxplot_comparacao(
                df_filtered,
                'is_coastal',
                grupo_labels={0: 'Interior', 1: 'Costeiro'}
            )
            st.plotly_chart(fig_cost_box, use_container_width=True)
        
        with col_cost2:
            st.markdown("#### 📊 Estatísticas Comparativas")
            
            df_costeiro = df_filtered[df_filtered['is_coastal'] == 1]
            df_interior = df_filtered[df_filtered['is_coastal'] == 0]
            
            cost_data = {
                'Métrica': ['Média UDAI', 'Mediana UDAI', 'Total'],
                'Costeiros': [
                    f"{df_costeiro['udai_score'].mean():.2f}" if len(df_costeiro) > 0 else "N/A",
                    f"{df_costeiro['udai_score'].median():.2f}" if len(df_costeiro) > 0 else "N/A",
                    len(df_costeiro)
                ],
                'Interior': [
                    f"{df_interior['udai_score'].mean():.2f}" if len(df_interior) > 0 else "N/A",
                    f"{df_interior['udai_score'].median():.2f}" if len(df_interior) > 0 else "N/A",
                    len(df_interior)
                ]
            }
            st.table(pd.DataFrame(cost_data))
    
    # ==================== ABA 5: ANÁLISE DE COMPONENTES ====================
    with tab5:
        st.header("📊 Análise Detalhada dos Componentes UDAI")
        
        st.markdown("""
        O UDAI é calculado com base em 4 componentes com pesos diferentes:
        - 🚆 **Ferrovia (40%)**: Acessibilidade a trens e metrô
        - 🚌 **Ônibus (35%)**: Transporte rodoviário
        - ♿ **Transporte Especial (15%)**: Acessibilidade para PcD
        - 🏗️ **Infraestrutura (10%)**: Qualidade geral da infraestrutura
        """)
        
        st.markdown("---")
        
        # Seletor de componente
        componente_selecionado = st.selectbox(
            "Selecione um componente para análise detalhada:",
            options=[
                "Ferrovia (40%)",
                "Ônibus (35%)",
                "Transporte Especial (15%)",
                "Infraestrutura (10%)"
            ]
        )
        
        # Mapear seleção para dados
        componente_map = {
            "Ferrovia (40%)": ('rail_score', 'Ferrovia'),
            "Ônibus (35%)": ('bus_score', 'Ônibus'),
            "Transporte Especial (15%)": ('special_transport_score', 'Transporte Especial'),
            "Infraestrutura (10%)": ('infrastructure_score', 'Infraestrutura')
        }
        
        comp_col, comp_nome = componente_map[componente_selecionado]
        
        # Análise do componente selecionado
        col_comp1, col_comp2 = st.columns(2)
        
        with col_comp1:
            st.subheader(f"📊 Distribuição - {comp_nome}")
            fig_dist = criar_distribuicao_componente(df_filtered, comp_col, comp_nome)
            st.plotly_chart(fig_dist, use_container_width=True)
        
        with col_comp2:
            st.subheader(f"🏆 Top 10 - {comp_nome}")
            tabela_top = criar_tabela_ranking_componente(df_filtered, comp_col, comp_nome, n=10)
            st.dataframe(tabela_top, use_container_width=True, hide_index=True)
        
        st.markdown("---")
        
        # Correlação entre componentes
        st.subheader("🔗 Correlação entre Componentes")
        
        col_corr1, col_corr2 = st.columns(2)
        
        with col_corr1:
            st.markdown("**Ferrovia vs UDAI Total**")
            fig_scatter1 = criar_scatter_componentes(
                df_filtered,
                'rail_score',
                'udai_score',
                {'x': 'Ferrovia', 'y': 'UDAI Total'}
            )
            st.plotly_chart(fig_scatter1, use_container_width=True)
        
        with col_corr2:
            st.markdown("**Ônibus vs UDAI Total**")
            fig_scatter2 = criar_scatter_componentes(
                df_filtered,
                'bus_score',
                'udai_score',
                {'x': 'Ônibus', 'y': 'UDAI Total'}
            )
            st.plotly_chart(fig_scatter2, use_container_width=True)
        
        st.markdown("---")
        
        # Estatísticas dos componentes
        st.subheader("📈 Estatísticas Resumidas dos Componentes")
        
        stats_componentes = {
            'Componente': ['Ferrovia', 'Ônibus', 'Transp. Especial', 'Infraestrutura'],
            'Peso': ['40%', '35%', '15%', '10%'],
            'Média': [
                f"{df_filtered['rail_score'].mean():.2f}",
                f"{df_filtered['bus_score'].mean():.2f}",
                f"{df_filtered['special_transport_score'].mean():.2f}",
                f"{df_filtered['infrastructure_score'].mean():.2f}"
            ],
            'Mediana': [
                f"{df_filtered['rail_score'].median():.2f}",
                f"{df_filtered['bus_score'].median():.2f}",
                f"{df_filtered['special_transport_score'].median():.2f}",
                f"{df_filtered['infrastructure_score'].median():.2f}"
            ],
            'Mínimo': [
                f"{df_filtered['rail_score'].min():.2f}",
                f"{df_filtered['bus_score'].min():.2f}",
                f"{df_filtered['special_transport_score'].min():.2f}",
                f"{df_filtered['infrastructure_score'].min():.2f}"
            ],
            'Máximo': [
                f"{df_filtered['rail_score'].max():.2f}",
                f"{df_filtered['bus_score'].max():.2f}",
                f"{df_filtered['special_transport_score'].max():.2f}",
                f"{df_filtered['infrastructure_score'].max():.2f}"
            ]
        }
        
        df_stats = pd.DataFrame(stats_componentes)
        st.table(df_stats)
    
    # Rodapé
    st.markdown("---")
    st.markdown("""
        <div style='text-align: center; color: #666; padding: 1rem 0;'>
            <p>Dashboard 2 - Mobilidade e Deslocamento nas Cidades</p>
            <p>Dados: Índice de Acessibilidade ao Deslocamento Urbano (UDAI)</p>
            <p>Estado de São Paulo - 644 Municípios</p>
        </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()