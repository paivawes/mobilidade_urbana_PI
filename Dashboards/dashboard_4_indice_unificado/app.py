"""
Dashboard 4 - Índice de Acessibilidade Unificado
Integração das 3 Premissas com Machine Learning

Este dashboard combina:
- Premissa 1: Barreiras Urbanas (35%)
- Premissa 2: Mobilidade/UDAI (35%)
- Premissa 3: Transporte/TASM (30%)

Usando técnicas de Machine Learning:
- PCA (Principal Component Analysis)
- K-Means Clustering
- Índice Ponderado
"""

import streamlit as st
import pandas as pd
import sys
from pathlib import Path

# Adicionar diretórios ao path
sys.path.append(str(Path(__file__).parent))

from utils import *
from ml import gerar_recomendacoes, PESOS_PREMISSAS, CATEGORIAS_INDICE

# ==================== CONFIGURAÇÃO ====================
st.set_page_config(
    page_title="Dashboard Índice Unificado",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== ESTILOS ====================
st.markdown("""
    <style>
    .main { padding: 0rem 1rem; }
    .stMetric {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
    }
    h1 {
        color: #1f77b4;
        padding-bottom: 10px;
        border-bottom: 3px solid #1f77b4;
    }
    .stAlert { background-color: #e3f2fd; border-left: 5px solid #2196f3; }
    </style>
""", unsafe_allow_html=True)

# ==================== FUNÇÃO PRINCIPAL ====================
def main():
    """Função principal do dashboard"""
    
    st.title("🎯 Dashboard do Índice de Acessibilidade Unificado")
    st.markdown("### Integração das 3 Premissas com Machine Learning")
    
    # Carregar e processar dados
    with st.spinner("🔄 Carregando e processando dados com Machine Learning..."):
        resultados = carregar_e_processar_dados_unificados()
    
    if resultados is None:
        st.error("❌ Erro ao carregar dados!")
        return
    
    df = resultados['df_final']
    pca_model = resultados['pca_model']
    kmeans_model = resultados['kmeans_model']
    variance_explained = resultados['variance_explained']
    metricas_kmeans = resultados['metricas_kmeans']
    
    # ==================== SIDEBAR ====================
    st.sidebar.header("🔍 Filtros")
    
    st.sidebar.info(f"""
    **Machine Learning Aplicado:**
    - ✅ PCA: {variance_explained[0]:.1%} + {variance_explained[1]:.1%} = {sum(variance_explained):.1%} variância
    - ✅ K-Means: Silhouette = {metricas_kmeans['silhouette_score']:.3f}
    - ✅ Índice Unificado calculado
    """)
    
    categorias_disponiveis = sorted(df['categoria'].unique())
    categorias_selecionadas = st.sidebar.multiselect(
        "Categorias:",
        options=categorias_disponiveis,
        default=categorias_disponiveis
    )
    
    indice_min = float(df['indice_unificado'].min())
    indice_max = float(df['indice_unificado'].max())
    faixa_indice = st.sidebar.slider(
        "Faixa do Índice:",
        min_value=indice_min,
        max_value=indice_max,
        value=(indice_min, indice_max),
        step=0.5
    )
    
    df_filtered = filtrar_dados(df, categorias_selecionadas, faixa_indice)
    
    st.sidebar.markdown("---")
    st.sidebar.markdown(f"**Total:** {len(df)} municípios")
    st.sidebar.markdown(f"**Filtrados:** {len(df_filtered)}")
    
    if len(df_filtered) == 0:
        st.error("⚠️ Nenhum município com os filtros selecionados!")
        return
    
    # ==================== ABAS ====================
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📊 Visão Geral",
        "🔍 Por Município",
        "🏆 Rankings",
        "🤖 Machine Learning",
        "📈 Comparação Premissas",
        "💡 Recomendações"
    ])
    
    # ==================== ABA 1: VISÃO GERAL ====================
    with tab1:
        st.header("📊 Visão Geral do Índice Unificado")
        
        st.success(f"""
        **Pesos Aplicados:**
        - Barreiras Urbanas: {PESOS_PREMISSAS['barreiras_urbanas']:.0%}
        - Mobilidade (UDAI): {PESOS_PREMISSAS['deslocamento_udai']:.0%}
        - Transporte (TASM): {PESOS_PREMISSAS['transporte_tasm']:.0%}
        """)
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Índice Médio", f"{df_filtered['indice_unificado'].mean():.1f}")
        with col2:
            melhor = df_filtered.loc[df_filtered['indice_unificado'].idxmax()]
            st.metric("Melhor Município", melhor['municipio'], f"{melhor['indice_unificado']:.1f}")
        with col3:
            pior = df_filtered.loc[df_filtered['indice_unificado'].idxmin()]
            st.metric("Município Crítico", pior['municipio'], f"{pior['indice_unificado']:.1f}")
        with col4:
            st.metric("Total Municípios", len(df_filtered))
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.plotly_chart(criar_grafico_distribuicao_indice(df_filtered), use_container_width=True)
        with col2:
            st.plotly_chart(criar_grafico_categorias(df_filtered), use_container_width=True)
        
        st.subheader("📋 Tabela Completa")
        df_display = df_filtered[[
            'municipio', 'indice_unificado', 'ranking', 'categoria',
            'score_barreiras', 'score_udai', 'score_tasm'
        ]].copy()
        df_display.columns = [
            'Município', 'Índice', 'Ranking', 'Categoria',
            'Barreiras', 'UDAI', 'TASM'
        ]
        df_display['Índice'] = df_display['Índice'].apply(lambda x: f"{x:.1f}")
        df_display['Barreiras'] = df_display['Barreiras'].apply(lambda x: f"{x:.1f}")
        df_display['UDAI'] = df_display['UDAI'].apply(lambda x: f"{x:.1f}")
        df_display['TASM'] = df_display['TASM'].apply(lambda x: f"{x:.1f}")
        
        st.dataframe(df_display.sort_values('Ranking'), use_container_width=True, height=400)
        
        st.subheader("📈 Estatísticas por Categoria")
        stats = obter_estatisticas_por_categoria(df_filtered)
        st.dataframe(stats, use_container_width=True)
    
    # ==================== ABA 2: POR MUNICÍPIO ====================
    with tab2:
        st.header("🔍 Análise Detalhada por Município")
        
        municipio_selecionado = st.selectbox(
            "Selecione um município:",
            options=sorted(df_filtered['municipio'].unique())
        )
        
        mun_data = obter_municipio_por_nome(df_filtered, municipio_selecionado)
        
        if mun_data is not None:
            st.subheader(f"📋 Ficha: {municipio_selecionado}")
            
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Índice Unificado", f"{mun_data['indice_unificado']:.1f}/100")
            with col2:
                st.metric("Ranking Estadual", f"{int(mun_data['ranking'])}º")
            with col3:
                st.metric("Percentil", f"{mun_data['percentil']:.1f}º")
            with col4:
                st.metric("Categoria", mun_data['categoria'])
            
            st.markdown("---")
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown("**Scores por Premissa:**")
                st.markdown(f"- Barreiras: **{mun_data['score_barreiras']:.1f}**/100")
                st.markdown(f"- UDAI: **{mun_data['score_udai']:.1f}**/100")
                st.markdown(f"- TASM: **{mun_data['score_tasm']:.1f}**/100")
            
            with col2:
                st.markdown("**Pontos Fortes/Fracos:**")
                st.markdown(f"- ✅ Ponto Forte: **{mun_data['ponto_forte']}**")
                st.markdown(f"- ⚠️ Ponto Fraco: **{mun_data['ponto_fraco']}**")
            
            with col3:
                st.markdown("**Categorias Originais:**")
                st.markdown(f"- Barreiras: {mun_data.get('categoria_barreiras', 'N/A')}")
                st.markdown(f"- UDAI: {mun_data.get('categoria_udai', 'N/A')}")
                st.markdown(f"- TASM: {mun_data.get('categoria_tasm', 'N/A')}")
            
            col1, col2 = st.columns(2)
            
            media_estadual = {
                'Barreiras Urbanas': df['score_barreiras'].mean(),
                'Mobilidade (UDAI)': df['score_udai'].mean(),
                'Transporte (TASM)': df['score_tasm'].mean()
            }
            
            with col1:
                st.plotly_chart(criar_radar_municipio(mun_data, media_estadual), use_container_width=True)
            
            with col2:
                gaps = calcular_gap_analysis(mun_data)
                st.plotly_chart(criar_grafico_gap_analysis(gaps), use_container_width=True)
            
            st.subheader("🔄 Municípios Similares")
            similares = obter_municipios_similares(df, mun_data, n=10)
            if not similares.empty:
                df_sim = similares[['municipio', 'indice_unificado', 'categoria', 'diferenca']].copy()
                df_sim.columns = ['Município', 'Índice', 'Categoria', 'Diferença']
                df_sim['Índice'] = df_sim['Índice'].apply(lambda x: f"{x:.1f}")
                df_sim['Diferença'] = df_sim['Diferença'].apply(lambda x: f"{x:.1f}")
                st.dataframe(df_sim, use_container_width=True, hide_index=True)
    
    # ==================== ABA 3: RANKINGS ====================
    with tab3:
        st.header("🏆 Rankings do Índice Unificado")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🥇 Top 20 Melhores")
            st.plotly_chart(criar_grafico_ranking(df_filtered, n=20, ascending=False),
                          use_container_width=True)
        
        with col2:
            st.subheader("⚠️ 20 Piores")
            st.plotly_chart(criar_grafico_ranking(df_filtered, n=20, ascending=True),
                          use_container_width=True)
    
    # ==================== ABA 4: MACHINE LEARNING ====================
    with tab4:
        st.header("🤖 Análise de Machine Learning")
        
        st.info("""
        **Técnicas Aplicadas:**
        1. **PCA (Análise de Componentes Principais)**: Reduz as 3 premissas em 2 componentes principais
        2. **K-Means Clustering**: Agrupa municípios em 5 categorias automaticamente
        """)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Variância Explicada (PCA)", f"{sum(variance_explained):.1%}")
        with col2:
            st.metric("Silhouette Score", f"{metricas_kmeans['silhouette_score']:.3f}")
        with col3:
            st.metric("Davies-Bouldin",f"{metricas_kmeans['davies_bouldin_score']:.3f}")
        
        st.subheader("📊 Visualização PCA")
        st.plotly_chart(criar_scatter_pca(df_filtered), use_container_width=True)
        
        st.subheader("📊 Análise dos Clusters")
        st.plotly_chart(criar_grafico_evolucao_cluster(df_filtered), use_container_width=True)
        
        st.markdown("**Interpretação:**")
        st.markdown("""
        - Cada ponto representa um município
        - Cores indicam a categoria determinada pelo K-Means
        - Municípios próximos têm perfis similares de acessibilidade
        - Componentes principais capturam {:.1%} da variância total
        """.format(sum(variance_explained)))
    
    # ==================== ABA 5: COMPARAÇÃO PREMISSAS ====================
    with tab5:
        st.header("📈 Comparação das 3 Premissas")
        
        st.plotly_chart(criar_grafico_premissas_media(df_filtered), use_container_width=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📊 Distribuição por Premissa")
            st.plotly_chart(criar_boxplot_premissas(df_filtered), use_container_width=True)
        
        with col2:
            st.subheader("🔗 Correlações")
            st.plotly_chart(criar_mapa_calor_premissas(df_filtered), use_container_width=True)
        
        st.subheader("📊 Matriz de Dispersão")
        st.plotly_chart(criar_scatter_matriz_premissas(df_filtered), use_container_width=True)
        
        st.subheader("📈 Análise Detalhada das Premissas")
        analise = obter_analise_premissas(df_filtered)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("**Barreiras Urbanas**")
            st.markdown(f"- Média: {analise['barreiras_urbanas']['media']:.1f}")
            st.markdown(f"- Desvio: {analise['barreiras_urbanas']['desvio']:.1f}")
            st.markdown(f"- % Crítico: {analise['barreiras_urbanas']['percentual_critico']:.1f}%")
        
        with col2:
            st.markdown("**Mobilidade (UDAI)**")
            st.markdown(f"- Média: {analise['deslocamento_udai']['media']:.1f}")
            st.markdown(f"- Desvio: {analise['deslocamento_udai']['desvio']:.1f}")
            st.markdown(f"- % Crítico: {analise['deslocamento_udai']['percentual_critico']:.1f}%")
        
        with col3:
            st.markdown("**Transporte (TASM)**")
            st.markdown(f"- Média: {analise['transporte_tasm']['media']:.1f}")
            st.markdown(f"- Desvio: {analise['transporte_tasm']['desvio']:.1f}")
            st.markdown(f"- % Crítico: {analise['transporte_tasm']['percentual_critico']:.1f}%")
    
    # ==================== ABA 6: RECOMENDAÇÕES ====================
    with tab6:
        st.header("💡 Recomendações de Políticas Públicas")
        
        st.markdown("""
        Esta seção fornece recomendações práticas baseadas no Índice de Acessibilidade Unificado,
        ajudando gestores públicos a priorizar investimentos e ações.
        """)
        
        municipio_rec = st.selectbox(
            "Selecione um município para recomendações:",
            options=sorted(df_filtered['municipio'].unique()),
            key='recomendacoes'
        )
        
        mun_rec = obter_municipio_por_nome(df_filtered, municipio_rec)
        
        if mun_rec is not None:
            st.subheader(f"📋 Recomendações para {municipio_rec}")
            
            col1, col2 = st.columns([1, 2])
            
            with col1:
                st.metric("Índice Atual", f"{mun_rec['indice_unificado']:.1f}/100")
                st.metric("Categoria", mun_rec['categoria'])
                st.metric("Ranking", f"{int(mun_rec['ranking'])}º de {len(df)}")
            
            with col2:
                gaps = calcular_gap_analysis(mun_rec)
                st.markdown("**Análise de Prioridades:**")
                st.markdown(f"- 🔴 **Maior gap:** {gaps['maior_gap']}")
                st.markdown(f"- 🟢 **Menor gap:** {gaps['menor_gap']}")
                st.markdown(f"- 📊 **Gap total:** {gaps['gap_total']:.1f} pontos até o ideal (100)")
            
            st.markdown("---")
            
            recomendacoes = gerar_recomendacoes(mun_rec)
            
            if recomendacoes['prioridade_alta']:
                st.error("**🚨 PRIORIDADE ALTA - Ações Urgentes:**")
                for rec in recomendacoes['prioridade_alta']:
                    st.markdown(f"- {rec}")
            
            if recomendacoes['prioridade_media']:
                st.warning("**⚠️ PRIORIDADE MÉDIA - Ações Importantes:**")
                for rec in recomendacoes['prioridade_media']:
                    st.markdown(f"- {rec}")
            
            if recomendacoes['pontos_fortes']:
                st.success("**✅ PONTOS FORTES - Manter e Expandir:**")
                for rec in recomendacoes['pontos_fortes']:
                    st.markdown(f"- {rec}")
            
            if recomendacoes['prioridade_baixa']:
                st.info("**ℹ️ PRIORIDADE BAIXA - Melhorias Graduais:**")
                for rec in recomendacoes['prioridade_baixa']:
                    st.markdown(f"- {rec}")
            
            st.markdown("---")
            st.markdown("**💡 Sugestões Gerais:**")
            st.markdown("""
            1. **Planejamento Integrado**: Abordar as 3 premissas de forma coordenada
            2. **Priorização por Gap**: Focar primeiro na premissa com maior lacuna
            3. **Benchmarking**: Aprender com municípios similares de melhor desempenho
            4. **Monitoramento**: Acompanhar evolução do índice regularmente
            5. **Participação Social**: Envolver cidadãos no planejamento de melhorias
            """)

# ==================== EXECUTAR ====================
if __name__ == "__main__":
    main()