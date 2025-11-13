"""
Dashboard 3 - Qualidade do Transporte Público (TASM)
Análise da Acessibilidade ao Transporte nos Municípios de São Paulo

TASM: Transportation Accessibility Scoring Methodology
Escala: 0-1 (0 = Crítico, 1 = Excelente)
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import sys

# Adicionar diretório utils ao path
sys.path.append(str(Path(__file__).parent))

from utils.data_loader import (
    carregar_e_processar_dados,
    obter_municipios_similares,
    filtrar_dados
)
from utils.visualizations import (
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

# ==================== CONFIGURAÇÃO DA PÁGINA ====================
st.set_page_config(
    page_title="Dashboard TASM - Qualidade do Transporte",
    page_icon="🚌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== ESTILOS CSS ====================
st.markdown("""
    <style>
    .main {
        padding: 0rem 1rem;
    }
    .stMetric {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
    }
    .metric-container {
        display: flex;
        justify-content: space-between;
        gap: 10px;
    }
    h1 {
        color: #1f77b4;
        padding-bottom: 10px;
        border-bottom: 3px solid #1f77b4;
    }
    h2 {
        color: #2c3e50;
        margin-top: 20px;
    }
    .stAlert {
        background-color: #fff3cd;
        border-left: 5px solid #ffc107;
        padding: 10px;
        border-radius: 5px;
    }
    </style>
""", unsafe_allow_html=True)

# ==================== FUNÇÃO PRINCIPAL ====================
def main():
    """Função principal do dashboard"""
    
    # Título do Dashboard
    st.title("🚌 Dashboard de Qualidade do Transporte Público - TASM")
    st.markdown("### Análise da Acessibilidade ao Transporte nos Municípios de São Paulo")
    
    # Carregar dados
    with st.spinner("Carregando dados..."):
        df = carregar_e_processar_dados()
    
    # ==================== SIDEBAR - FILTROS ====================
    st.sidebar.header("🔍 Filtros")
    
    # Filtro por categoria
    categorias_disponiveis = sorted(df['categoria_pt'].unique())
    categorias_selecionadas = st.sidebar.multiselect(
        "Categoria de Acessibilidade:",
        options=categorias_disponiveis,
        default=categorias_disponiveis,
        help="Selecione uma ou mais categorias para filtrar"
    )
    
    # Filtro por faixa de score
    score_min = float(df['adjusted_score'].min())
    score_max = float(df['adjusted_score'].max())
    faixa_score = st.sidebar.slider(
        "Faixa de Score TASM:",
        min_value=score_min,
        max_value=score_max,
        value=(score_min, score_max),
        step=0.01,
        format="%.3f",
        help="Filtre municípios por faixa de pontuação TASM (0-1)"
    )
    
    # Aplicar filtros
    df_filtered = filtrar_dados(df, categorias_selecionadas, faixa_score)
    
    # Informações sobre filtros
    st.sidebar.markdown("---")
    st.sidebar.markdown(f"**Total de Municípios:** {len(df)}")
    st.sidebar.markdown(f"**Municípios Filtrados:** {len(df_filtered)}")
    
    # Alerta se nenhum município foi encontrado
    if len(df_filtered) == 0:
        st.error("⚠️ Nenhum município encontrado com os filtros selecionados. Ajuste os filtros.")
        return
    
    # Calcular médias estaduais dos componentes
    media_infrastructure = df['infrastructure_score'].mean()
    media_service = df['service_availability_score'].mean()
    media_investment = df['investment_indicators_score'].mean()
    media_feedback = df['citizen_feedback_score'].mean()
    
    media_estadual_componentes = {
        'Infraestrutura': media_infrastructure,
        'Disponibilidade de Serviços': media_service,
        'Indicadores de Investimento': media_investment,
        'Feedback dos Cidadãos': media_feedback
    }
    
    # ==================== ABAS DO DASHBOARD ====================
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Visão Geral",
        "🔍 Análise por Município",
        "🏆 Rankings",
        "📈 Análise de Componentes",
        "⚠️ Qualidade dos Dados"
    ])
    
    # ==================== ABA 1: VISÃO GERAL ====================
    with tab1:
        st.header("📊 Visão Geral da Acessibilidade ao Transporte")
        
        # Alerta sobre limitações dos dados
        st.warning("""
        ⚠️ **Importante:** Os dados TASM apresentam limitações significativas:
        - **Infraestrutura** e **Indicadores de Investimento** estão zerados para todos os municípios
        - Apenas 2 categorias presentes: **Crítico** e **Insuficiente**
        - Nível de confiança dos dados: **40%** (baixo)
        - Dados concentrados principalmente em São Paulo capital
        """)
        
        # Métricas principais
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            media_tasm = df_filtered['adjusted_score'].mean()
            st.metric(
                "Score TASM Médio",
                f"{media_tasm:.3f}",
                delta=f"{(media_tasm - df['adjusted_score'].mean()):.3f}" if len(df_filtered) < len(df) else None,
                help="Pontuação média de acessibilidade ao transporte (0-1)"
            )
        
        with col2:
            total_municipios = len(df_filtered)
            st.metric(
                "Total de Municípios",
                f"{total_municipios}",
                help="Número total de municípios analisados"
            )
        
        with col3:
            melhor_municipio = df_filtered.loc[df_filtered['adjusted_score'].idxmax()]
            st.metric(
                "Melhor Município",
                melhor_municipio['Municipio'],
                f"{melhor_municipio['adjusted_score']:.3f}",
                help="Município com maior score TASM"
            )
        
        with col4:
            pior_municipio = df_filtered.loc[df_filtered['adjusted_score'].idxmin()]
            st.metric(
                "Município Crítico",
                pior_municipio['Municipio'],
                f"{pior_municipio['adjusted_score']:.3f}",
                delta_color="inverse",
                help="Município com menor score TASM"
            )
        
        # Gráficos principais
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Distribuição dos Scores TASM")
            fig_hist = criar_histograma_tasm(df_filtered)
            st.plotly_chart(fig_hist, use_container_width=True)
        
        with col2:
            st.subheader("Municípios por Categoria")
            fig_cat = criar_grafico_categorias(df_filtered)
            st.plotly_chart(fig_cat, use_container_width=True)
        
        # Tabela detalhada
        st.subheader("📋 Dados Detalhados")
        
        # Preparar dados para exibição
        df_display = df_filtered[[
            'Municipio', 'adjusted_score', 'tasm_rank', 'categoria_pt',
            'service_availability_score', 'citizen_feedback_score', 'confidence_level'
        ]].copy()
        
        df_display.columns = [
            'Município', 'Score TASM', 'Ranking', 'Categoria',
            'Disponibilidade de Serviços', 'Feedback dos Cidadãos', 'Nível de Confiança'
        ]
        
        # Formatar números
        df_display['Score TASM'] = df_display['Score TASM'].apply(lambda x: f"{x:.3f}")
        df_display['Disponibilidade de Serviços'] = df_display['Disponibilidade de Serviços'].apply(lambda x: f"{x:.3f}")
        df_display['Feedback dos Cidadãos'] = df_display['Feedback dos Cidadãos'].apply(lambda x: f"{x:.3f}")
        df_display['Nível de Confiança'] = df_display['Nível de Confiança'].apply(lambda x: f"{x:.1%}")
        
        st.dataframe(
            df_display.sort_values('Ranking'),
            use_container_width=True,
            height=400
        )
        
        # Estatísticas resumidas
        st.subheader("📈 Estatísticas Resumidas")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("**Distribuição por Categoria:**")
            categoria_counts = df_filtered['categoria_pt'].value_counts()
            for cat, count in categoria_counts.items():
                pct = (count / len(df_filtered)) * 100
                st.markdown(f"- {cat}: {count} ({pct:.1f}%)")
        
        with col2:
            st.markdown("**Estatísticas do Score TASM:**")
            st.markdown(f"- Média: {df_filtered['adjusted_score'].mean():.3f}")
            st.markdown(f"- Mediana: {df_filtered['adjusted_score'].median():.3f}")
            st.markdown(f"- Desvio Padrão: {df_filtered['adjusted_score'].std():.3f}")
            st.markdown(f"- Mínimo: {df_filtered['adjusted_score'].min():.3f}")
            st.markdown(f"- Máximo: {df_filtered['adjusted_score'].max():.3f}")
        
        with col3:
            st.markdown("**Médias dos Componentes:**")
            st.markdown(f"- Infraestrutura: {df_filtered['infrastructure_score'].mean():.3f} ⚠️")
            st.markdown(f"- Serviços: {df_filtered['service_availability_score'].mean():.3f}")
            st.markdown(f"- Investimento: {df_filtered['investment_indicators_score'].mean():.3f} ⚠️")
            st.markdown(f"- Feedback: {df_filtered['citizen_feedback_score'].mean():.3f}")
    
    # ==================== ABA 2: ANÁLISE POR MUNICÍPIO ====================
    with tab2:
        st.header("🔍 Análise Detalhada por Município")
        
        # Seletor de município
        municipio_selecionado = st.selectbox(
            "Selecione um município:",
            options=sorted(df_filtered['Municipio'].unique()),
            help="Escolha um município para ver análise detalhada"
        )
        
        # Obter dados do município
        municipio_data = df_filtered[df_filtered['Municipio'] == municipio_selecionado].iloc[0]
        
        # Ficha do município
        st.subheader(f"📋 Ficha do Município: {municipio_selecionado}")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Score TASM", f"{municipio_data['adjusted_score']:.3f}")
        
        with col2:
            st.metric("Ranking Estadual", f"{int(municipio_data['tasm_rank'])}º")
        
        with col3:
            percentil = ((len(df) - municipio_data['tasm_rank'] + 1) / len(df)) * 100
            st.metric("Percentil", f"{percentil:.1f}º")
        
        with col4:
            st.metric("Categoria", municipio_data['categoria_pt'])
        
        # Informações adicionais
        st.markdown("---")
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Score Original vs Ajustado:**")
            st.markdown(f"- Score Original: {municipio_data['original_score']:.3f}")
            st.markdown(f"- Score Ajustado: {municipio_data['adjusted_score']:.3f}")
            ajuste = municipio_data['adjusted_score'] - municipio_data['original_score']
            st.markdown(f"- Diferença: {ajuste:.3f}")
        
        with col2:
            st.markdown("**Nível de Confiança dos Dados:**")
            st.markdown(f"- Confiança: {municipio_data['confidence_level']:.1%}")
            st.markdown(f"- Ajuste Geográfico: {municipio_data['geographic_adjustment']:.2f}")
            st.markdown(f"- Ajuste Demográfico: {municipio_data['demographic_adjustment']:.2f}")
        
        # Gráficos de análise
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Análise dos 4 Componentes TASM")
            fig_comp = criar_grafico_componentes_barras(municipio_data, media_estadual_componentes)
            st.plotly_chart(fig_comp, use_container_width=True)
            
            st.info("""
            ℹ️ **Nota:** Infraestrutura e Investimento estão zerados para todos os municípios 
            devido à indisponibilidade de dados.
            """)
        
        with col2:
            st.subheader("Comparação com Média Estadual")
            fig_radar = criar_radar_comparativo(municipio_data, media_estadual_componentes)
            st.plotly_chart(fig_radar, use_container_width=True)
        
        # Municípios similares
        st.subheader("🔄 Municípios com Score Similar")
        municipios_similares = obter_municipios_similares(df, municipio_data, n=10)
        
        if not municipios_similares.empty:
            df_similares = municipios_similares[[
                'Municipio', 'adjusted_score', 'tasm_rank', 'categoria_pt', 'diferenca'
            ]].copy()
            
            df_similares.columns = ['Município', 'Score TASM', 'Ranking', 'Categoria', 'Diferença']
            df_similares['Score TASM'] = df_similares['Score TASM'].apply(lambda x: f"{x:.3f}")
            df_similares['Diferença'] = df_similares['Diferença'].apply(lambda x: f"{x:.3f}")
            
            st.dataframe(df_similares, use_container_width=True, hide_index=True)
        else:
            st.info("Nenhum município similar encontrado.")
    
    # ==================== ABA 3: RANKINGS ====================
    with tab3:
        st.header("🏆 Rankings de Acessibilidade ao Transporte")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🥇 Top 20 Melhores Municípios")
            fig_top = criar_grafico_ranking(df_filtered, n=20, ascending=False)
            st.plotly_chart(fig_top, use_container_width=True)
        
        with col2:
            st.subheader("⚠️ Bottom 20 Municípios Críticos")
            fig_bottom = criar_grafico_ranking(df_filtered, n=20, ascending=True)
            st.plotly_chart(fig_bottom, use_container_width=True)
        
        # Rankings por componente
        st.subheader("📊 Rankings por Componente")
        
        componentes_disponiveis = {
            'Disponibilidade de Serviços': 'service_availability_score',
            'Feedback dos Cidadãos': 'citizen_feedback_score'
        }
        
        col1, col2 = st.columns(2)
        
        for i, (nome_comp, col_comp) in enumerate(componentes_disponiveis.items()):
            with [col1, col2][i]:
                st.markdown(f"**Top 5 - {nome_comp}**")
                tabela = criar_tabela_ranking_componente(df_filtered, col_comp, nome_comp, n=5)
                st.dataframe(tabela, use_container_width=True, hide_index=True)
    
    # ==================== ABA 4: ANÁLISE DE COMPONENTES ====================
    with tab4:
        st.header("📈 Análise Detalhada dos Componentes TASM")
        
        # Alerta sobre componentes zerados
        st.warning("""
        ⚠️ **Limitação dos Dados:** Apenas 2 dos 4 componentes TASM possuem dados:
        - ✅ **Disponibilidade de Serviços** (service_availability_score)
        - ✅ **Feedback dos Cidadãos** (citizen_feedback_score)
        - ❌ **Infraestrutura** (infrastructure_score = 0 para todos)
        - ❌ **Indicadores de Investimento** (investment_indicators_score = 0 para todos)
        """)
        
        # Seletor de componente
        componente_selecionado = st.selectbox(
            "Selecione um componente para análise:",
            options=list(componentes_disponiveis.keys()),
            help="Escolha um componente para ver análise detalhada"
        )
        
        col_componente = componentes_disponiveis[componente_selecionado]
        
        # Gráficos de análise
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader(f"Distribuição - {componente_selecionado}")
            fig_dist = criar_distribuicao_componente(df_filtered, col_componente, componente_selecionado)
            st.plotly_chart(fig_dist, use_container_width=True)
        
        with col2:
            st.subheader(f"Top 10 - {componente_selecionado}")
            tabela_top = criar_tabela_ranking_componente(df_filtered, col_componente, componente_selecionado, n=10)
            st.dataframe(tabela_top, use_container_width=True, hide_index=True)
        
        # Correlação entre componentes
        st.subheader("🔗 Correlação entre Componentes")
        
        fig_scatter = criar_scatter_componentes(
            df_filtered,
            'service_availability_score',
            'citizen_feedback_score',
            {
                'x': 'Disponibilidade de Serviços',
                'y': 'Feedback dos Cidadãos',
                'title': 'Relação entre Disponibilidade de Serviços e Feedback dos Cidadãos'
            }
        )
        st.plotly_chart(fig_scatter, use_container_width=True)
        
        # Estatísticas do componente
        st.subheader("📊 Estatísticas do Componente")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Média", f"{df_filtered[col_componente].mean():.3f}")
        
        with col2:
            st.metric("Mediana", f"{df_filtered[col_componente].median():.3f}")
        
        with col3:
            st.metric("Mínimo", f"{df_filtered[col_componente].min():.3f}")
        
        with col4:
            st.metric("Máximo", f"{df_filtered[col_componente].max():.3f}")
    
    # ==================== ABA 5: QUALIDADE DOS DADOS ====================
    with tab5:
        st.header("⚠️ Análise da Qualidade dos Dados TASM")
        
        st.markdown("""
        Esta aba apresenta informações sobre a qualidade e limitações dos dados TASM, 
        ajudando a entender melhor os resultados e suas interpretações.
        """)
        
        # Nível de confiança
        st.subheader("📊 Nível de Confiança dos Dados")
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig_conf = criar_analise_confianca(df_filtered)
            st.plotly_chart(fig_conf, use_container_width=True)
        
        with col2:
            confianca_media = df_filtered['confidence_level'].mean()
            st.metric("Confiança Média", f"{confianca_media:.1%}")
            
            st.markdown(f"""
            **Interpretação:**
            - Todos os municípios têm confiança de **{confianca_media:.1%}**
            - Isso indica **baixa qualidade** dos dados
            - Muitos dados foram **imputados** (estimados)
            - Concentração em São Paulo capital
            """)
        
        # Comparação de scores
        st.subheader("🔄 Score Original vs Score Ajustado")
        
        fig_comp_scores = criar_comparacao_scores(df_filtered)
        st.plotly_chart(fig_comp_scores, use_container_width=True)
        
        # Componentes zerados
        st.subheader("❌ Componentes com Dados Zerados")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Infraestrutura (35% do peso total)**")
            st.markdown(f"- Municípios com dados: 0 de {len(df)}")
            st.markdown(f"- Score médio: {df['infrastructure_score'].mean():.3f}")
            st.markdown(f"- Impacto: **Alto** - componente mais importante")
            
            st.progress(0.0)
            st.caption("0% dos dados disponíveis")
        
        with col2:
            st.markdown("**Indicadores de Investimento (20% do peso total)**")
            st.markdown(f"- Municípios com dados: 0 de {len(df)}")
            st.markdown(f"- Score médio: {df['investment_indicators_score'].mean():.3f}")
            st.markdown(f"- Impacto: **Médio** - terceiro componente")
            
            st.progress(0.0)
            st.caption("0% dos dados disponíveis")
        
        # Componentes com dados
        st.subheader("✅ Componentes com Dados Disponíveis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Disponibilidade de Serviços (30% do peso total)**")
            pct_service = (df['service_availability_score'] > 0).sum() / len(df)
            st.markdown(f"- Municípios com dados: {(df['service_availability_score'] > 0).sum()} de {len(df)}")
            st.markdown(f"- Score médio: {df['service_availability_score'].mean():.3f}")
            st.markdown(f"- Impacto: **Alto** - segundo componente")
            
            st.progress(pct_service)
            st.caption(f"{pct_service:.1%} dos dados disponíveis")
        
        with col2:
            st.markdown("**Feedback dos Cidadãos (15% do peso total)**")
            pct_feedback = (df['citizen_feedback_score'] > 0).sum() / len(df)
            st.markdown(f"- Municípios com dados: {(df['citizen_feedback_score'] > 0).sum()} de {len(df)}")
            st.markdown(f"- Score médio: {df['citizen_feedback_score'].mean():.3f}")
            st.markdown(f"- Impacto: **Baixo** - quarto componente")
            
            st.progress(pct_feedback)
            st.caption(f"{pct_feedback:.1%} dos dados disponíveis")
        
        # Recomendações
        st.subheader("💡 Recomendações para Uso dos Dados")
        
        st.info("""
        **Considerações importantes ao usar estes dados:**
        
        1. **Limitação de Componentes:** Apenas 2 dos 4 componentes têm dados (55% do peso total zerado)
        2. **Baixa Confiança:** Nível de confiança de 40% indica muita imputação de dados
        3. **Concentração Geográfica:** Dados mais confiáveis para São Paulo capital
        4. **Interpretação Cautelosa:** Os scores refletem principalmente "Disponibilidade de Serviços" e "Feedback"
        5. **Uso Comparativo:** Melhor usar para comparações relativas entre municípios do que valores absolutos
        
        **Sugestões:**
        - Priorizar análises de "Disponibilidade de Serviços" (componente mais completo)
        - Considerar "Feedback dos Cidadãos" como indicador complementar
        - Tratar scores como **indicativos** e não como medidas precisas
        - Complementar com outras fontes de dados quando possível
        """)

# ==================== EXECUTAR APLICAÇÃO ====================
if __name__ == "__main__":
    main()