"""
Módulo de Visualizações do Índice Unificado
Dashboard 4 - Machine Learning e Integração
"""

import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np

# Paleta de cores para categorias
CORES_CATEGORIAS = {
    'Excelente': '#1e88e5',
    'Bom': '#43a047',
    'Regular': '#fdd835',
    'Insuficiente': '#fb8c00',
    'Crítico': '#e53935'
}

def criar_grafico_distribuicao_indice(df):
    """Histograma da distribuição do índice unificado"""
    fig = go.Figure()
    
    fig.add_trace(go.Histogram(
        x=df['indice_unificado'],
        nbinsx=30,
        marker_color='#1f77b4',
        opacity=0.7,
        hovertemplate='<b>Faixa:</b> %{x:.1f}<br><b>Municípios:</b> %{y}<extra></extra>'
    ))
    
    media = df['indice_unificado'].mean()
    fig.add_vline(x=media, line_dash="dash", line_color="red",
                  annotation_text=f"Média: {media:.1f}")
    
    fig.update_layout(
        title="Distribuição do Índice de Acessibilidade Unificado",
        xaxis_title="Índice Unificado (0-100)",
        yaxis_title="Número de Municípios",
        showlegend=False,
        plot_bgcolor='white',
        height=400
    )
    
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
    
    return fig

def criar_grafico_categorias(df):
    """Gráfico de barras por categoria"""
    categoria_counts = df['categoria'].value_counts().reset_index()
    categoria_counts.columns = ['Categoria', 'Quantidade']
    
    ordem = ['Excelente', 'Bom', 'Regular', 'Insuficiente', 'Crítico']
    categoria_counts['ordem'] = categoria_counts['Categoria'].apply(
        lambda x: ordem.index(x) if x in ordem else 999
    )
    categoria_counts = categoria_counts.sort_values('ordem')
    categoria_counts['cor'] = categoria_counts['Categoria'].map(CORES_CATEGORIAS)
    
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=categoria_counts['Categoria'],
        y=categoria_counts['Quantidade'],
        marker_color=categoria_counts['cor'],
        text=categoria_counts['Quantidade'],
        textposition='outside',
        hovertemplate='<b>%{x}</b><br>Municípios: %{y}<br>%{customdata:.1f}%<extra></extra>',
        customdata=(categoria_counts['Quantidade'] / len(df)) * 100
    ))
    
    fig.update_layout(
        title="Municípios por Categoria de Acessibilidade",
        xaxis_title="Categoria",
        yaxis_title="Número de Municípios",
        showlegend=False,
        plot_bgcolor='white',
        height=400
    )
    
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
    
    return fig

def criar_scatter_pca(df):
    """Scatter plot dos componentes PCA"""
    fig = px.scatter(
        df,
        x='pca_component_1',
        y='pca_component_2',
        color='categoria',
        color_discrete_map=CORES_CATEGORIAS,
        hover_data={
            'municipio': True,
            'indice_unificado': ':.1f',
            'pca_component_1': ':.2f',
            'pca_component_2': ':.2f',
            'categoria': True
        },
        labels={
            'pca_component_1': 'Componente Principal 1',
            'pca_component_2': 'Componente Principal 2',
            'categoria': 'Categoria'
        },
        title='Análise de Componentes Principais (PCA)'
    )
    
    fig.update_traces(marker=dict(size=8, opacity=0.7))
    fig.update_layout(plot_bgcolor='white', height=500)
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='lightgray', zeroline=True)
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='lightgray', zeroline=True)
    
    return fig

def criar_grafico_premissas_media(df):
    """Gráfico comparando médias das 3 premissas"""
    medias = {
        'Barreiras Urbanas': df['score_barreiras'].mean(),
        'Mobilidade (UDAI)': df['score_udai'].mean(),
        'Transporte (TASM)': df['score_tasm'].mean()
    }
    
    cores_premissas = ['#5e35b1', '#00897b', '#f4511e']
    
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=list(medias.keys()),
        y=list(medias.values()),
        marker_color=cores_premissas,
        text=[f'{v:.1f}' for v in medias.values()],
        textposition='outside',
        hovertemplate='<b>%{x}</b><br>Média: %{y:.1f}<extra></extra>'
    ))
    
    fig.update_layout(
        title="Comparação das Médias das 3 Premissas",
        xaxis_title="Premissa",
        yaxis_title="Score Médio (0-100)",
        showlegend=False,
        plot_bgcolor='white',
        height=400
    )
    
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='lightgray', range=[0, 100])
    
    return fig

def criar_radar_municipio(municipio_data, media_estadual):
    """Gráfico radar comparando município com média estadual"""
    categorias = ['Barreiras Urbanas', 'Mobilidade (UDAI)', 'Transporte (TASM)']
    
    valores_municipio = [
        municipio_data['score_barreiras'],
        municipio_data['score_udai'],
        municipio_data['score_tasm']
    ]
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatterpolar(
        r=valores_municipio,
        theta=categorias,
        fill='toself',
        name='Município',
        line_color='#1f77b4',
        fillcolor='rgba(31, 119, 180, 0.3)'
    ))
    
    fig.add_trace(go.Scatterpolar(
        r=list(media_estadual.values()),
        theta=categorias,
        fill='toself',
        name='Média Estadual',
        line_color='red',
        line_dash='dash',
        fillcolor='rgba(255, 0, 0, 0.1)'
    ))
    
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
        showlegend=True,
        title="Comparação com Média Estadual",
        height=400
    )
    
    return fig

def criar_grafico_ranking(df, n=20, ascending=True):
    """Gráfico de ranking horizontal"""
    df_sorted = df.sort_values('indice_unificado', ascending=ascending).head(n)
    df_sorted = df_sorted.iloc[::-1]
    
    cores = df_sorted['categoria'].map(CORES_CATEGORIAS)
    
    fig = go.Figure()
    fig.add_trace(go.Bar(
        y=df_sorted['municipio'],
        x=df_sorted['indice_unificado'],
        orientation='h',
        marker_color=cores,
        text=df_sorted['indice_unificado'].apply(lambda x: f'{x:.1f}'),
        textposition='outside',
        hovertemplate='<b>%{y}</b><br>Índice: %{x:.1f}<br>Ranking: %{customdata}<extra></extra>',
        customdata=df_sorted['ranking'].astype(int)
    ))
    
    titulo = f"{'Bottom' if ascending else 'Top'} {n} Municípios"
    
    fig.update_layout(
        title=titulo,
        xaxis_title="Índice Unificado (0-100)",
        yaxis_title="",
        showlegend=False,
        plot_bgcolor='white',
        height=600,
        margin=dict(l=150)
    )
    
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='lightgray', range=[0, 100])
    fig.update_yaxes(showgrid=False)
    
    return fig

def criar_mapa_calor_premissas(df):
    """Mapa de calor das correlações entre premissas"""
    from utils.data_loader import calcular_correlacoes
    
    corr_matrix = calcular_correlacoes(df)
    
    fig = go.Figure(data=go.Heatmap(
        z=corr_matrix.values,
        x=corr_matrix.columns,
        y=corr_matrix.index,
        colorscale='RdBu',
        zmid=0,
        text=corr_matrix.values.round(2),
        texttemplate='%{text}',
        textfont={"size": 12},
        hovertemplate='<b>%{y}</b> vs <b>%{x}</b><br>Correlação: %{z:.3f}<extra></extra>'
    ))
    
    fig.update_layout(
        title="Matriz de Correlação entre Premissas",
        height=400,
        xaxis=dict(side='bottom'),
        yaxis=dict(side='left')
    )
    
    return fig

def criar_boxplot_premissas(df):
    """Box plot comparando as 3 premissas"""
    df_melted = pd.DataFrame({
        'Premissa': ['Barreiras Urbanas'] * len(df) + ['Mobilidade (UDAI)'] * len(df) + ['Transporte (TASM)'] * len(df),
        'Score': list(df['score_barreiras']) + list(df['score_udai']) + list(df['score_tasm'])
    })
    
    fig = px.box(
        df_melted,
        x='Premissa',
        y='Score',
        color='Premissa',
        color_discrete_sequence=['#5e35b1', '#00897b', '#f4511e'],
        title='Distribuição dos Scores por Premissa'
    )
    
    fig.update_layout(
        showlegend=False,
        plot_bgcolor='white',
        height=400,
        yaxis_title="Score (0-100)"
    )
    
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='lightgray', range=[0, 100])
    
    return fig

def criar_scatter_matriz_premissas(df):
    """Scatter matrix mostrando relações entre premissas"""
    fig = px.scatter_matrix(
        df,
        dimensions=['score_barreiras', 'score_udai', 'score_tasm', 'indice_unificado'],
        color='categoria',
        color_discrete_map=CORES_CATEGORIAS,
        labels={
            'score_barreiras': 'Barreiras',
            'score_udai': 'UDAI',
            'score_tasm': 'TASM',
            'indice_unificado': 'Índice'
        },
        title='Matriz de Dispersão - Relações entre Premissas'
    )
    
    fig.update_traces(diagonal_visible=False, marker=dict(size=4, opacity=0.5))
    fig.update_layout(height=800)
    
    return fig

def criar_grafico_gap_analysis(gaps):
    """Gráfico de análise de gaps"""
    categorias = ['Barreiras', 'UDAI', 'TASM']
    valores = [gaps['gap_barreiras'], gaps['gap_udai'], gaps['gap_tasm']]
    cores = ['#d32f2f' if v == max(valores) else '#1976d2' if v == min(valores) else '#757575' 
             for v in valores]
    
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=categorias,
        y=valores,
        marker_color=cores,
        text=[f'{v:.1f}' for v in valores],
        textposition='outside',
        hovertemplate='<b>%{x}</b><br>Gap: %{y:.1f} pontos<extra></extra>'
    ))
    
    fig.update_layout(
        title="Análise de Gaps (Lacunas) do Município",
        xaxis_title="Premissa",
        yaxis_title="Gap (pontos para 100)",
        showlegend=False,
        plot_bgcolor='white',
        height=400,
        annotations=[
            dict(x=0.5, y=1.1, xref='paper', yref='paper',
                 text=f"<b>Maior gap:</b> {gaps['maior_gap']} | <b>Menor gap:</b> {gaps['menor_gap']}",
                 showarrow=False, font=dict(size=12))
        ]
    )
    
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
    
    return fig

def criar_grafico_evolucao_cluster(df):
    """Gráfico mostrando distribuição por cluster"""
    cluster_stats = df.groupby('cluster_ordenado').agg({
        'municipio': 'count',
        'indice_unificado': 'mean'
    }).reset_index()
    
    cluster_stats['categoria'] = cluster_stats['cluster_ordenado'].map({
        0: 'Excelente', 1: 'Bom', 2: 'Regular', 3: 'Insuficiente', 4: 'Crítico'
    })
    cluster_stats['cor'] = cluster_stats['categoria'].map(CORES_CATEGORIAS)
    
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=("Quantidade por Cluster", "Índice Médio por Cluster"),
        specs=[[{"type": "bar"}, {"type": "bar"}]]
    )
    
    fig.add_trace(
        go.Bar(
            x=cluster_stats['categoria'],
            y=cluster_stats['municipio'],
            marker_color=cluster_stats['cor'],
            text=cluster_stats['municipio'],
            textposition='outside',
            name='Quantidade'
        ),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Bar(
            x=cluster_stats['categoria'],
            y=cluster_stats['indice_unificado'],
            marker_color=cluster_stats['cor'],
            text=cluster_stats['indice_unificado'].apply(lambda x: f'{x:.1f}'),
            textposition='outside',
            name='Índice Médio'
        ),
        row=1, col=2
    )
    
    fig.update_layout(
        title_text="Análise dos Clusters (K-Means)",
        showlegend=False,
        plot_bgcolor='white',
        height=400
    )
    
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
    
    return fig