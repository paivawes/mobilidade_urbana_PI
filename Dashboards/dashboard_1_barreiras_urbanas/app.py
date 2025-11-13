"""
Dashboard de Acessibilidade Urbana - Barreiras Urbanas
Análise da facilidade de acesso nas cidades do Estado de São Paulo
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import sys

# Adicionar utils ao path
sys.path.append(str(Path(__file__).parent))

from utils.data_loader import carregar_dados
from utils.visualizations import (
    criar_mapa_acessibilidade,
    criar_histograma_distribuicao,
    criar_grafico_radar,
    criar_grafico_barras_top,
    criar_scatter_populacao
)

# Configuração da página
st.set_page_config(
    page_title="Acessibilidade Urbana - SP",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Cores padronizadas
CORES_ACESSIBILIDADE = {
    'Crítico': '#d32f2f',
    'Insuficiente': '#f57c00',
    'Regular': '#fbc02d',
    'Bom': '#689f38',
    'Excelente': '#1976d2'
}

def categorizar_acessibilidade(score):
    """Categoriza o score de acessibilidade"""
    if score >= 75:
        return 'Excelente'
    elif score >= 50:
        return 'Bom'
    elif score >= 25:
        return 'Regular'
    elif score >= 10:
        return 'Insuficiente'
    else:
        return 'Crítico'

@st.cache_data
def processar_dados():
    """Carrega e processa os dados de acessibilidade"""
    df = carregar_dados()
    
    # Adicionar categoria de acessibilidade
    df['categoria'] = df['accessibility_score'].apply(categorizar_acessibilidade)
    
    # Adicionar faixa populacional
    def categorizar_populacao(pop):
        if pop >= 500000:
            return 'Grande (>500k)'
        elif pop >= 100000:
            return 'Média (100k-500k)'
        elif pop >= 50000:
            return 'Pequena (50k-100k)'
        else:
            return 'Muito Pequena (<50k)'
    
    df['faixa_populacional'] = df['population'].apply(categorizar_populacao)
    
    return df

def main():
    """Função principal do dashboard"""
    
    # Título principal
    st.title("🏙️ Facilidade de Acesso nas Cidades de São Paulo")
    st.markdown("### Análise de Acessibilidade Urbana nos 645 Municípios")
    
    # Carregar dados
    with st.spinner('Carregando dados...'):
        df = processar_dados()
    
    # Sidebar com filtros
    st.sidebar.header("🔍 Filtros")
    
    # Filtro de categoria
    categorias_selecionadas = st.sidebar.multiselect(
        "Categoria de Acessibilidade",
        options=['Crítico', 'Insuficiente', 'Regular', 'Bom', 'Excelente'],
        default=['Crítico', 'Insuficiente', 'Regular', 'Bom', 'Excelente']
    )
    
    # Filtro de população
    faixas_selecionadas = st.sidebar.multiselect(
        "Faixa Populacional",
        options=['Muito Pequena (<50k)', 'Pequena (50k-100k)', 'Média (100k-500k)', 'Grande (>500k)'],
        default=['Muito Pequena (<50k)', 'Pequena (50k-100k)', 'Média (100k-500k)', 'Grande (>500k)']
    )
    
    # Aplicar filtros
    df_filtrado = df[
        (df['categoria'].isin(categorias_selecionadas)) &
        (df['faixa_populacional'].isin(faixas_selecionadas))
    ]
    
    # Abas do dashboard
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🏠 Visão Geral",
        "🔍 Análise por Município",
        "🏆 Rankings",
        "🗺️ Análise Regional",
        "📊 Comparações"
    ])
    
    # ==================== ABA 1: VISÃO GERAL ====================
    with tab1:
        st.header("Visão Geral da Acessibilidade Urbana")
        
        # Métricas principais
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            media_geral = df_filtrado['accessibility_score'].mean()
            st.metric(
                "Nota Média Estadual",
                f"{media_geral:.1f}",
                delta=None,
                help="Média de acessibilidade dos municípios filtrados"
            )
        
        with col2:
            total_municipios = len(df_filtrado)
            st.metric(
                "Municípios Analisados",
                f"{total_municipios}",
                delta=None,
                help="Total de municípios após aplicar filtros"
            )
        
        with col3:
            criticos = len(df_filtrado[df_filtrado['categoria'] == 'Crítico'])
            pct_criticos = (criticos / len(df_filtrado) * 100) if len(df_filtrado) > 0 else 0
            st.metric(
                "Municípios Críticos",
                f"{criticos}",
                delta=f"{pct_criticos:.1f}%",
                delta_color="inverse",
                help="Municípios com nota < 10"
            )
        
        with col4:
            excelentes = len(df_filtrado[df_filtrado['categoria'] == 'Excelente'])
            pct_excelentes = (excelentes / len(df_filtrado) * 100) if len(df_filtrado) > 0 else 0
            st.metric(
                "Municípios Excelentes",
                f"{excelentes}",
                delta=f"{pct_excelentes:.1f}%",
                delta_color="normal",
                help="Municípios com nota ≥ 75"
            )
        
        st.markdown("---")
        
        # Gráficos principais
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("📍 Mapa de Acessibilidade")
            fig_mapa = criar_mapa_acessibilidade(df_filtrado)
            st.plotly_chart(fig_mapa, use_container_width=True)
        
        with col2:
            st.subheader("📊 Distribuição de Notas")
            fig_hist = criar_histograma_distribuicao(df_filtrado)
            st.plotly_chart(fig_hist, use_container_width=True)
            
            # Tabela de distribuição por categoria
            st.subheader("Distribuição por Categoria")
            dist_categoria = df_filtrado['categoria'].value_counts().reset_index()
            dist_categoria.columns = ['Categoria', 'Quantidade']
            dist_categoria['Percentual'] = (dist_categoria['Quantidade'] / dist_categoria['Quantidade'].sum() * 100).round(1)
            st.dataframe(dist_categoria, hide_index=True, use_container_width=True)
    
    # ==================== ABA 2: ANÁLISE POR MUNICÍPIO ====================
    with tab2:
        st.header("🔍 Análise Detalhada por Município")
        
        # Busca de município
        municipio_selecionado = st.selectbox(
            "Selecione um município para análise detalhada:",
            options=sorted(df['municipality'].unique()),
            index=0
        )
        
        # Dados do município selecionado
        dados_municipio = df[df['municipality'] == municipio_selecionado].iloc[0]
        
        # Informações principais
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric(
                "Nota de Acessibilidade",
                f"{dados_municipio['accessibility_score']:.1f}",
                help="Escala de 0 a 100"
            )
            categoria_cor = CORES_ACESSIBILIDADE[dados_municipio['categoria']]
            st.markdown(f"**Categoria:** <span style='color:{categoria_cor}; font-size:20px'>●</span> {dados_municipio['categoria']}", unsafe_allow_html=True)
        
        with col2:
            # Calcular ranking
            df_sorted = df.sort_values('accessibility_score', ascending=False).reset_index(drop=True)
            ranking = df_sorted[df_sorted['municipality'] == municipio_selecionado].index[0] + 1
            st.metric(
                "Posição no Ranking",
                f"{ranking}º",
                help=f"De {len(df)} municípios"
            )
            percentil = ((len(df) - ranking) / len(df) * 100)
            st.markdown(f"**Percentil:** {percentil:.1f}%")
        
        with col3:
            st.metric(
                "População Estimada",
                f"{int(dados_municipio['population']):,}".replace(',', '.'),
                help="Habitantes"
            )
            st.markdown(f"**Faixa:** {dados_municipio['faixa_populacional']}")
        
        st.markdown("---")
        
        # Gráficos de comparação
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Comparação com Média Estadual")
            fig_radar = criar_grafico_radar(dados_municipio, df['accessibility_score'].mean())
            st.plotly_chart(fig_radar, use_container_width=True)
        
        with col2:
            st.subheader("Municípios Similares (mesma faixa populacional)")
            municipios_similares = df[df['faixa_populacional'] == dados_municipio['faixa_populacional']].nlargest(10, 'accessibility_score')
            
            fig_similar = go.Figure()
            fig_similar.add_trace(go.Bar(
                x=municipios_similares['accessibility_score'],
                y=municipios_similares['municipality'],
                orientation='h',
                marker=dict(
                    color=municipios_similares['accessibility_score'],
                    colorscale='RdYlGn',
                    showscale=False
                ),
                text=municipios_similares['accessibility_score'].round(1),
                textposition='auto'
            ))
            
            fig_similar.update_layout(
                title="Top 10 na mesma faixa populacional",
                xaxis_title="Nota de Acessibilidade",
                yaxis_title="",
                height=400
            )
            st.plotly_chart(fig_similar, use_container_width=True)
        
        # Informações adicionais
        st.subheader("📍 Localização e Detalhes")
        col1, col2 = st.columns(2)
        
        with col1:
            st.write(f"**Latitude:** {dados_municipio['latitude']:.4f}")
            st.write(f"**Longitude:** {dados_municipio['longitude']:.4f}")
        
        with col2:
            st.write(f"**Score Bruto:** {dados_municipio['raw_accessibility_score']:.2f}")
            st.write(f"**Score Normalizado:** {dados_municipio['accessibility_score']:.2f}")
    
    # ==================== ABA 3: RANKINGS ====================
    with tab3:
        st.header("🏆 Rankings de Acessibilidade")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🥇 Top 20 - Maior Acessibilidade")
            top20 = df_filtrado.nlargest(20, 'accessibility_score')[['municipality', 'accessibility_score', 'population', 'categoria']]
            top20 = top20.reset_index(drop=True)
            top20.index = range(1, len(top20) + 1)
            top20.columns = ['Município', 'Nota', 'População', 'Categoria']
            
            # Formatar população
            top20['População'] = top20['População'].apply(lambda x: f"{int(x):,}".replace(',', '.'))
            
            st.dataframe(
                top20.style.background_gradient(subset=['Nota'], cmap='RdYlGn', vmin=0, vmax=100),
                use_container_width=True,
                height=600
            )
            
            # Gráfico de barras
            fig_top = criar_grafico_barras_top(df_filtrado, top_n=20, ascending=False)
            st.plotly_chart(fig_top, use_container_width=True)
        
        with col2:
            st.subheader("⚠️ Bottom 20 - Municípios Críticos")
            bottom20 = df_filtrado.nsmallest(20, 'accessibility_score')[['municipality', 'accessibility_score', 'population', 'categoria']]
            bottom20 = bottom20.reset_index(drop=True)
            bottom20.index = range(1, len(bottom20) + 1)
            bottom20.columns = ['Município', 'Nota', 'População', 'Categoria']
            
            # Formatar população
            bottom20['População'] = bottom20['População'].apply(lambda x: f"{int(x):,}".replace(',', '.'))
            
            st.dataframe(
                bottom20.style.background_gradient(subset=['Nota'], cmap='RdYlGn_r', vmin=0, vmax=100),
                use_container_width=True,
                height=600
            )
            
            # Gráfico de barras
            fig_bottom = criar_grafico_barras_top(df_filtrado, top_n=20, ascending=True)
            st.plotly_chart(fig_bottom, use_container_width=True)
    
    # ==================== ABA 4: ANÁLISE REGIONAL ====================
    with tab4:
        st.header("🗺️ Análise por Região e Características")
        
        # Análise por faixa populacional
        st.subheader("Acessibilidade por Faixa Populacional")
        
        analise_pop = df_filtrado.groupby('faixa_populacional').agg({
            'accessibility_score': ['mean', 'median', 'min', 'max', 'count']
        }).round(2)
        
        analise_pop.columns = ['Média', 'Mediana', 'Mínimo', 'Máximo', 'Quantidade']
        analise_pop = analise_pop.reset_index()
        analise_pop.columns = ['Faixa Populacional', 'Média', 'Mediana', 'Mínimo', 'Máximo', 'Quantidade']
        
        st.dataframe(analise_pop, use_container_width=True, hide_index=True)
        
        # Gráficos
        col1, col2 = st.columns(2)
        
        with col1:
            # Box plot por faixa
            fig_box = px.box(
                df_filtrado,
                x='faixa_populacional',
                y='accessibility_score',
                color='faixa_populacional',
                title='Distribuição de Notas por Faixa Populacional',
                labels={
                    'faixa_populacional': 'Faixa Populacional',
                    'accessibility_score': 'Nota de Acessibilidade'
                }
            )
            fig_box.update_layout(showlegend=False, height=400)
            st.plotly_chart(fig_box, use_container_width=True)
        
        with col2:
            # Scatter população vs acessibilidade
            fig_scatter = criar_scatter_populacao(df_filtrado)
            st.plotly_chart(fig_scatter, use_container_width=True)
        
        st.markdown("---")
        
        # Análise por categoria
        st.subheader("Distribuição Geográfica por Categoria")
        
        fig_categoria_mapa = px.scatter_geo(
            df_filtrado,
            lat='latitude',
            lon='longitude',
            color='categoria',
            hover_name='municipality',
            hover_data={
                'accessibility_score': ':.1f',
                'population': ':,',
                'latitude': False,
                'longitude': False
            },
            size='population',
            title='Municípios por Categoria de Acessibilidade',
            color_discrete_map=CORES_ACESSIBILIDADE,
            fitbounds='locations'
        )
        
        fig_categoria_mapa.update_geos(
            visible=False,
            showcountries=False,
            showcoastlines=False,
            showlakes=False
        )
        
        fig_categoria_mapa.update_layout(height=600)
        st.plotly_chart(fig_categoria_mapa, use_container_width=True)
    
    # ==================== ABA 5: COMPARAÇÕES ====================
    with tab5:
        st.header("📊 Comparações Detalhadas")
        
        # Seleção de múltiplos municípios para comparação
        st.subheader("Comparar Municípios")
        
        municipios_comparar = st.multiselect(
            "Selecione até 5 municípios para comparar:",
            options=sorted(df['municipality'].unique()),
            default=['São Paulo', 'Campinas', 'Santos'] if all(x in df['municipality'].values for x in ['São Paulo', 'Campinas', 'Santos']) else [],
            max_selections=5
        )
        
        if municipios_comparar:
            df_comparacao = df[df['municipality'].isin(municipios_comparar)]
            
            # Tabela comparativa
            st.subheader("Tabela Comparativa")
            tabela_comp = df_comparacao[['municipality', 'accessibility_score', 'population', 'categoria']].copy()
            tabela_comp.columns = ['Município', 'Nota', 'População', 'Categoria']
            tabela_comp['População'] = tabela_comp['População'].apply(lambda x: f"{int(x):,}".replace(',', '.'))
            
            st.dataframe(
                tabela_comp.style.background_gradient(subset=['Nota'], cmap='RdYlGn', vmin=0, vmax=100),
                hide_index=True,
                use_container_width=True
            )
            
            # Gráficos comparativos
            col1, col2 = st.columns(2)
            
            with col1:
                # Gráfico de barras
                fig_comp_bar = go.Figure()
                fig_comp_bar.add_trace(go.Bar(
                    x=df_comparacao['municipality'],
                    y=df_comparacao['accessibility_score'],
                    marker=dict(
                        color=df_comparacao['accessibility_score'],
                        colorscale='RdYlGn',
                        showscale=True,
                        colorbar=dict(title="Nota")
                    ),
                    text=df_comparacao['accessibility_score'].round(1),
                    textposition='auto'
                ))
                
                fig_comp_bar.update_layout(
                    title='Comparação de Notas',
                    xaxis_title='Município',
                    yaxis_title='Nota de Acessibilidade',
                    height=400
                )
                st.plotly_chart(fig_comp_bar, use_container_width=True)
            
            with col2:
                # Gráfico de pizza populacional
                fig_pizza = px.pie(
                    df_comparacao,
                    values='population',
                    names='municipality',
                    title='Distribuição Populacional'
                )
                fig_pizza.update_layout(height=400)
                st.plotly_chart(fig_pizza, use_container_width=True)
        else:
            st.info("👆 Selecione municípios acima para visualizar comparações")
        
        st.markdown("---")
        
        # Estatísticas gerais vs filtradas
        st.subheader("Comparação: Dados Filtrados vs Estado Completo")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric(
                "Média (Filtrado)",
                f"{df_filtrado['accessibility_score'].mean():.1f}",
                delta=None
            )
            st.metric(
                "Média (Estado)",
                f"{df['accessibility_score'].mean():.1f}",
                delta=None
            )
        
        with col2:
            st.metric(
                "Mediana (Filtrado)",
                f"{df_filtrado['accessibility_score'].median():.1f}",
                delta=None
            )
            st.metric(
                "Mediana (Estado)",
                f"{df['accessibility_score'].median():.1f}",
                delta=None
            )
        
        with col3:
            st.metric(
                "Desvio Padrão (Filtrado)",
                f"{df_filtrado['accessibility_score'].std():.1f}",
                delta=None
            )
            st.metric(
                "Desvio Padrão (Estado)",
                f"{df['accessibility_score'].std():.1f}",
                delta=None
            )
    
    # Rodapé
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666; padding: 20px;'>
        <p><strong>Dashboard de Acessibilidade Urbana - Estado de São Paulo</strong></p>
        <p>Dados baseados em análise multicritério de barreiras urbanas | Projeto PI 2025</p>
        <p>📊 Total de municípios analisados: 645 | 📈 Escala: 0 (crítico) a 100 (excelente)</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()