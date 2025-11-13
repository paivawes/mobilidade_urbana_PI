"""
Módulo de visualizações para o dashboard de acessibilidade urbana

Funções de criação de gráficos interativos usando Plotly
"""

import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np

# Cores padronizadas para categorias de acessibilidade
CORES_ACESSIBILIDADE = {
    'Crítico': '#d32f2f',
    'Insuficiente': '#f57c00',
    'Regular': '#fbc02d',
    'Bom': '#689f38',
    'Excelente': '#1976d2'
}

def criar_mapa_acessibilidade(df):
    """
    Cria mapa interativo de acessibilidade dos municípios
    
    Args:
        df (pd.DataFrame): DataFrame com dados dos municípios
    
    Returns:
        plotly.graph_objects.Figure: Mapa interativo
    """
    # Adicionar categoria se não existir
    if 'categoria' not in df.columns:
        df['categoria'] = df['accessibility_score'].apply(
            lambda x: 'Excelente' if x >= 75 else 
                     'Bom' if x >= 50 else 
                     'Regular' if x >= 25 else 
                     'Insuficiente' if x >= 10 else 'Crítico'
        )
    
    fig = px.scatter_geo(
        df,
        lat='latitude',
        lon='longitude',
        color='accessibility_score',
        hover_name='municipality',
        hover_data={
            'accessibility_score': ':.1f',
            'population': ':,',
            'categoria': True,
            'latitude': False,
            'longitude': False
        },
        size='population',
        size_max=30,
        color_continuous_scale='RdYlGn',
        range_color=[0, 100],
        title='Mapa de Acessibilidade dos Municípios de São Paulo',
        labels={
            'accessibility_score': 'Nota de Acessibilidade',
            'population': 'População',
            'categoria': 'Categoria'
        }
    )
    
    # Ajustar o mapa para focar no estado de São Paulo
    fig.update_geos(
        visible=False,
        showcountries=False,
        showcoastlines=False,
        showlakes=False,
        fitbounds='locations',
        center=dict(lat=-22.5, lon=-48.5)
    )
    
    fig.update_layout(
        height=500,
        coloraxis_colorbar=dict(
            title="Nota",
            tickvals=[0, 25, 50, 75, 100],
            ticktext=['0 (Crítico)', '25', '50', '75', '100 (Excelente)']
        )
    )
    
    return fig

def criar_histograma_distribuicao(df):
    """
    Cria histograma da distribuição de notas de acessibilidade
    
    Args:
        df (pd.DataFrame): DataFrame com dados dos municípios
    
    Returns:
        plotly.graph_objects.Figure: Histograma
    """
    fig = go.Figure()
    
    fig.add_trace(go.Histogram(
        x=df['accessibility_score'],
        nbinsx=20,
        marker=dict(
            color=df['accessibility_score'],
            colorscale='RdYlGn',
            showscale=False,
            line=dict(color='white', width=1)
        ),
        hovertemplate='Nota: %{x}<br>Municípios: %{y}<extra></extra>'
    ))
    
    # Adicionar linha da média
    media = df['accessibility_score'].mean()
    fig.add_vline(
        x=media,
        line_dash="dash",
        line_color="red",
        annotation_text=f"Média: {media:.1f}",
        annotation_position="top"
    )
    
    fig.update_layout(
        title='Distribuição das Notas de Acessibilidade',
        xaxis_title='Nota de Acessibilidade',
        yaxis_title='Número de Municípios',
        height=400,
        showlegend=False
    )
    
    return fig

def criar_grafico_radar(dados_municipio, media_estadual):
    """
    Cria gráfico de radar comparando município com média estadual
    
    Args:
        dados_municipio (pd.Series): Dados do município selecionado
        media_estadual (float): Média estadual de acessibilidade
    
    Returns:
        plotly.graph_objects.Figure: Gráfico de radar
    """
    categorias = ['Acessibilidade<br>Geral', 'Em relação à<br>Média Estadual', 'Posição<br>Relativa']
    
    # Normalizar valores para 0-100
    nota_municipio = dados_municipio['accessibility_score']
    diferenca_media = ((nota_municipio - media_estadual) / media_estadual * 100) if media_estadual > 0 else 0
    diferenca_media_norm = max(0, min(100, diferenca_media + 50))  # Normalizar para 0-100
    
    # Calcular posição relativa (assumindo que temos o rank)
    # Como não temos rank direto, vamos usar o score normalizado
    posicao_relativa = nota_municipio
    
    valores_municipio = [nota_municipio, diferenca_media_norm, posicao_relativa]
    valores_media = [media_estadual, 50, media_estadual]  # 50 é o ponto neutro
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatterpolar(
        r=valores_municipio,
        theta=categorias,
        fill='toself',
        name=dados_municipio['municipality'],
        line_color='#1976d2',
        fillcolor='rgba(25, 118, 210, 0.3)'
    ))
    
    fig.add_trace(go.Scatterpolar(
        r=valores_media,
        theta=categorias,
        fill='toself',
        name='Média Estadual',
        line_color='#d32f2f',
        fillcolor='rgba(211, 47, 47, 0.1)'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100]
            )
        ),
        showlegend=True,
        height=400,
        title='Comparação com Estado'
    )
    
    return fig

def criar_grafico_barras_top(df, top_n=20, ascending=False):
    """
    Cria gráfico de barras horizontais para top/bottom municípios
    
    Args:
        df (pd.DataFrame): DataFrame com dados
        top_n (int): Número de municípios a mostrar
        ascending (bool): Se True, mostra os piores; se False, os melhores
    
    Returns:
        plotly.graph_objects.Figure: Gráfico de barras
    """
    if ascending:
        df_sorted = df.nsmallest(top_n, 'accessibility_score')
        titulo = f'Bottom {top_n} Municípios - Menor Acessibilidade'
        colorscale = 'Reds'
    else:
        df_sorted = df.nlargest(top_n, 'accessibility_score')
        titulo = f'Top {top_n} Municípios - Maior Acessibilidade'
        colorscale = 'Greens'
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=df_sorted['accessibility_score'],
        y=df_sorted['municipality'],
        orientation='h',
        marker=dict(
            color=df_sorted['accessibility_score'],
            colorscale=colorscale,
            showscale=False,
            line=dict(color='white', width=1)
        ),
        text=df_sorted['accessibility_score'].round(1),
        textposition='auto',
        hovertemplate='<b>%{y}</b><br>Nota: %{x:.1f}<extra></extra>'
    ))
    
    fig.update_layout(
        title=titulo,
        xaxis_title='Nota de Acessibilidade',
        yaxis_title='',
        height=600,
        yaxis={'categoryorder': 'total ascending' if ascending else 'total descending'}
    )
    
    return fig

def criar_scatter_populacao(df):
    """
    Cria gráfico de dispersão População vs Acessibilidade
    
    Args:
        df (pd.DataFrame): DataFrame com dados
    
    Returns:
        plotly.graph_objects.Figure: Scatter plot
    """
    if 'categoria' not in df.columns:
        df['categoria'] = df['accessibility_score'].apply(
            lambda x: 'Excelente' if x >= 75 else 
                     'Bom' if x >= 50 else 
                     'Regular' if x >= 25 else 
                     'Insuficiente' if x >= 10 else 'Crítico'
        )
    
    fig = px.scatter(
        df,
        x='population',
        y='accessibility_score',
        color='categoria',
        hover_name='municipality',
        hover_data={
            'population': ':,',
            'accessibility_score': ':.1f',
            'categoria': True
        },
        color_discrete_map=CORES_ACESSIBILIDADE,
        title='População vs Acessibilidade',
        labels={
            'population': 'População',
            'accessibility_score': 'Nota de Acessibilidade',
            'categoria': 'Categoria'
        },
        log_x=True  # Escala logarítmica para melhor visualização
    )
    
    # Adicionar linha de tendência
    # Criar dados para linha de tendência (em escala log)
    x_log = np.log10(df['population'])
    y = df['accessibility_score']
    z = np.polyfit(x_log, y, 1)
    p = np.poly1d(z)
    
    x_line = np.logspace(np.log10(df['population'].min()), 
                         np.log10(df['population'].max()), 100)
    y_line = p(np.log10(x_line))
    
    fig.add_trace(go.Scatter(
        x=x_line,
        y=y_line,
        mode='lines',
        name='Tendência',
        line=dict(color='gray', dash='dash'),
        hoverinfo='skip'
    ))
    
    fig.update_layout(
        height=400,
        showlegend=True,
        legend=dict(
            orientation="v",
            yanchor="top",
            y=1,
            xanchor="left",
            x=1.02
        )
    )
    
    return fig

def criar_grafico_categoria_pizza(df):
    """
    Cria gráfico de pizza com distribuição por categoria
    
    Args:
        df (pd.DataFrame): DataFrame com dados
    
    Returns:
        plotly.graph_objects.Figure: Gráfico de pizza
    """
    if 'categoria' not in df.columns:
        df['categoria'] = df['accessibility_score'].apply(
            lambda x: 'Excelente' if x >= 75 else 
                     'Bom' if x >= 50 else 
                     'Regular' if x >= 25 else 
                     'Insuficiente' if x >= 10 else 'Crítico'
        )
    
    contagem = df['categoria'].value_counts()
    
    fig = go.Figure(data=[go.Pie(
        labels=contagem.index,
        values=contagem.values,
        marker=dict(colors=[CORES_ACESSIBILIDADE[cat] for cat in contagem.index]),
        textinfo='label+percent',
        hovertemplate='<b>%{label}</b><br>Municípios: %{value}<br>Percentual: %{percent}<extra></extra>'
    )])
    
    fig.update_layout(
        title='Distribuição por Categoria de Acessibilidade',
        height=400
    )
    
    return fig