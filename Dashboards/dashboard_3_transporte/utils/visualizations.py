"""
Módulo de Visualizações TASM
Dashboard 3 - Qualidade do Transporte Público
"""

import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np

# Paleta de cores para categorias TASM
CORES_CATEGORIAS = {
    'Excelente': '#1e88e5',      # Azul forte
    'Bom': '#43a047',            # Verde
    'Regular': '#fdd835',         # Amarelo
    'Insuficiente': '#fb8c00',   # Laranja
    'Crítico': '#e53935'         # Vermelho
}

# Paleta de cores para componentes TASM
CORES_COMPONENTES = {
    'Infraestrutura': '#5e35b1',                    # Roxo
    'Disponibilidade de Serviços': '#00897b',      # Verde-azulado
    'Indicadores de Investimento': '#f4511e',      # Laranja forte
    'Feedback dos Cidadãos': '#3949ab'             # Azul índigo
}

def criar_histograma_tasm(df):
    """
    Cria histograma da distribuição dos scores TASM
    
    Args:
        df (pd.DataFrame): DataFrame com dados TASM
        
    Returns:
        go.Figure: Gráfico Plotly
    """
    fig = go.Figure()
    
    fig.add_trace(go.Histogram(
        x=df['adjusted_score'],
        nbinsx=30,
        marker_color='#1f77b4',
        opacity=0.7,
        name='Distribuição',
        hovertemplate='<b>Faixa:</b> %{x:.3f}<br><b>Municípios:</b> %{y}<extra></extra>'
    ))
    
    # Adicionar linha de média
    media = df['adjusted_score'].mean()
    fig.add_vline(
        x=media,
        line_dash="dash",
        line_color="red",
        annotation_text=f"Média: {media:.3f}",
        annotation_position="top"
    )
    
    fig.update_layout(
        title="Distribuição dos Scores TASM",
        xaxis_title="Score TASM (0-1)",
        yaxis_title="Número de Municípios",
        showlegend=False,
        hovermode='closest',
        plot_bgcolor='white',
        height=400
    )
    
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
    
    return fig

def criar_grafico_categorias(df):
    """
    Cria gráfico de barras com contagem de municípios por categoria
    
    Args:
        df (pd.DataFrame): DataFrame com dados TASM
        
    Returns:
        go.Figure: Gráfico Plotly
    """
    # Contar municípios por categoria
    categoria_counts = df['categoria_pt'].value_counts().reset_index()
    categoria_counts.columns = ['Categoria', 'Quantidade']
    
    # Ordenar categorias
    ordem_categorias = ['Excelente', 'Bom', 'Regular', 'Insuficiente', 'Crítico']
    categoria_counts['ordem'] = categoria_counts['Categoria'].apply(
        lambda x: ordem_categorias.index(x) if x in ordem_categorias else 999
    )
    categoria_counts = categoria_counts.sort_values('ordem')
    
    # Adicionar cores
    categoria_counts['cor'] = categoria_counts['Categoria'].map(CORES_CATEGORIAS)
    
    # Criar gráfico
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=categoria_counts['Categoria'],
        y=categoria_counts['Quantidade'],
        marker_color=categoria_counts['cor'],
        text=categoria_counts['Quantidade'],
        textposition='outside',
        hovertemplate='<b>%{x}</b><br>Municípios: %{y}<br>Percentual: %{customdata:.1f}%<extra></extra>',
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

def criar_grafico_componentes_barras(municipio_data, media_estadual_componentes):
    """
    Cria gráfico de barras horizontais comparando componentes do município com média estadual
    
    Args:
        municipio_data (pd.Series): Dados do município
        media_estadual_componentes (dict): Médias estaduais dos componentes
        
    Returns:
        go.Figure: Gráfico Plotly
    """
    # Preparar dados
    componentes = {
        'Infraestrutura': municipio_data['infrastructure_score'],
        'Disponibilidade de Serviços': municipio_data['service_availability_score'],
        'Indicadores de Investimento': municipio_data['investment_indicators_score'],
        'Feedback dos Cidadãos': municipio_data['citizen_feedback_score']
    }
    
    # Criar dataframe para visualização
    df_viz = pd.DataFrame({
        'Componente': list(componentes.keys()),
        'Município': list(componentes.values()),
        'Média Estadual': [media_estadual_componentes[k] for k in componentes.keys()]
    })
    
    # Adicionar cores
    df_viz['cor'] = df_viz['Componente'].map(CORES_COMPONENTES)
    
    # Criar gráfico
    fig = go.Figure()
    
    # Barras do município
    fig.add_trace(go.Bar(
        y=df_viz['Componente'],
        x=df_viz['Município'],
        name='Município',
        orientation='h',
        marker_color=df_viz['cor'],
        text=df_viz['Município'].apply(lambda x: f'{x:.3f}'),
        textposition='outside',
        hovertemplate='<b>%{y}</b><br>Score: %{x:.3f}<extra></extra>'
    ))
    
    # Linha de média estadual
    for i, row in df_viz.iterrows():
        fig.add_shape(
            type='line',
            y0=i - 0.4,
            y1=i + 0.4,
            x0=row['Média Estadual'],
            x1=row['Média Estadual'],
            line=dict(color='red', width=2, dash='dash')
        )
    
    fig.update_layout(
        title="Comparação dos 4 Componentes TASM",
        xaxis_title="Score (0-1)",
        yaxis_title="",
        showlegend=True,
        plot_bgcolor='white',
        height=400,
        annotations=[
            dict(
                x=1,
                y=1.15,
                xref='paper',
                yref='paper',
                text='<span style="color:red">━━</span> Média Estadual',
                showarrow=False,
                xanchor='right'
            )
        ]
    )
    
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='lightgray', range=[0, 1])
    fig.update_yaxes(showgrid=False)
    
    return fig

def criar_radar_comparativo(municipio_data, media_estadual_componentes):
    """
    Cria gráfico radar comparando município com média estadual
    
    Args:
        municipio_data (pd.Series): Dados do município
        media_estadual_componentes (dict): Médias estaduais dos componentes
        
    Returns:
        go.Figure: Gráfico Plotly
    """
    # Preparar dados
    categorias = list(media_estadual_componentes.keys())
    
    valores_municipio = [
        municipio_data['infrastructure_score'],
        municipio_data['service_availability_score'],
        municipio_data['investment_indicators_score'],
        municipio_data['citizen_feedback_score']
    ]
    
    valores_media = [media_estadual_componentes[k] for k in categorias]
    
    # Criar gráfico
    fig = go.Figure()
    
    # Município
    fig.add_trace(go.Scatterpolar(
        r=valores_municipio,
        theta=categorias,
        fill='toself',
        name='Município',
        line_color='#1f77b4',
        fillcolor='rgba(31, 119, 180, 0.3)'
    ))
    
    # Média Estadual
    fig.add_trace(go.Scatterpolar(
        r=valores_media,
        theta=categorias,
        fill='toself',
        name='Média Estadual',
        line_color='red',
        line_dash='dash',
        fillcolor='rgba(255, 0, 0, 0.1)'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 1]
            )
        ),
        showlegend=True,
        title="Radar Comparativo de Componentes",
        height=400
    )
    
    return fig

def criar_grafico_ranking(df, n=20, ascending=True):
    """
    Cria gráfico de barras horizontais com ranking de municípios
    
    Args:
        df (pd.DataFrame): DataFrame com dados
        n (int): Número de municípios a exibir
        ascending (bool): Se True, mostra os piores; se False, os melhores
        
    Returns:
        go.Figure: Gráfico Plotly
    """
    # Ordenar e pegar top N
    df_sorted = df.sort_values('adjusted_score', ascending=ascending).head(n)
    
    # Inverter ordem para exibição (maior no topo)
    df_sorted = df_sorted.iloc[::-1]
    
    # Adicionar cores por categoria
    cores = df_sorted['categoria_pt'].map(CORES_CATEGORIAS)
    
    # Criar gráfico
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        y=df_sorted['Municipio'],
        x=df_sorted['adjusted_score'],
        orientation='h',
        marker_color=cores,
        text=df_sorted['adjusted_score'].apply(lambda x: f'{x:.3f}'),
        textposition='outside',
        hovertemplate='<b>%{y}</b><br>Score: %{x:.3f}<br>Ranking: %{customdata}<extra></extra>',
        customdata=df_sorted['tasm_rank'].astype(int)
    ))
    
    titulo = f"{'Bottom' if ascending else 'Top'} {n} Municípios"
    
    fig.update_layout(
        title=titulo,
        xaxis_title="Score TASM (0-1)",
        yaxis_title="",
        showlegend=False,
        plot_bgcolor='white',
        height=600,
        margin=dict(l=150)
    )
    
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='lightgray', range=[0, 1])
    fig.update_yaxes(showgrid=False)
    
    return fig

def criar_scatter_componentes(df, comp_x, comp_y, labels):
    """
    Cria gráfico de dispersão entre dois componentes
    
    Args:
        df (pd.DataFrame): DataFrame com dados
        comp_x (str): Coluna para eixo X
        comp_y (str): Coluna para eixo Y
        labels (dict): Dicionário com labels para x, y e title
        
    Returns:
        go.Figure: Gráfico Plotly
    """
    # Adicionar cores por categoria
    cores = df['categoria_pt'].map(CORES_CATEGORIAS)
    
    fig = px.scatter(
        df,
        x=comp_x,
        y=comp_y,
        color='categoria_pt',
        color_discrete_map=CORES_CATEGORIAS,
        hover_data={
            'Municipio': True,
            comp_x: ':.3f',
            comp_y: ':.3f',
            'adjusted_score': ':.3f',
            'categoria_pt': True
        },
        labels={
            comp_x: labels.get('x', comp_x),
            comp_y: labels.get('y', comp_y),
            'categoria_pt': 'Categoria'
        },
        title=labels.get('title', 'Correlação entre Componentes')
    )
    
    fig.update_traces(marker=dict(size=8, opacity=0.6))
    
    fig.update_layout(
        plot_bgcolor='white',
        height=500,
        hovermode='closest'
    )
    
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
    
    return fig

def criar_distribuicao_componente(df, componente, nome_componente):
    """
    Cria histograma da distribuição de um componente específico
    
    Args:
        df (pd.DataFrame): DataFrame com dados
        componente (str): Nome da coluna do componente
        nome_componente (str): Nome do componente para exibição
        
    Returns:
        go.Figure: Gráfico Plotly
    """
    fig = go.Figure()
    
    fig.add_trace(go.Histogram(
        x=df[componente],
        nbinsx=30,
        marker_color=CORES_COMPONENTES.get(nome_componente, '#1f77b4'),
        opacity=0.7,
        hovertemplate='<b>Faixa:</b> %{x:.3f}<br><b>Municípios:</b> %{y}<extra></extra>'
    ))
    
    # Linha de média
    media = df[componente].mean()
    fig.add_vline(
        x=media,
        line_dash="dash",
        line_color="red",
        annotation_text=f"Média: {media:.3f}",
        annotation_position="top"
    )
    
    fig.update_layout(
        title=f"Distribuição - {nome_componente}",
        xaxis_title="Score (0-1)",
        yaxis_title="Número de Municípios",
        showlegend=False,
        plot_bgcolor='white',
        height=400
    )
    
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
    
    return fig

def criar_tabela_ranking_componente(df, componente, nome_componente, n=5):
    """
    Cria tabela com top N municípios de um componente
    
    Args:
        df (pd.DataFrame): DataFrame com dados
        componente (str): Nome da coluna do componente
        nome_componente (str): Nome do componente para exibição
        n (int): Número de municípios a retornar
        
    Returns:
        pd.DataFrame: DataFrame formatado para exibição
    """
    # Ordenar por componente
    df_sorted = df.sort_values(componente, ascending=False).head(n)
    
    # Criar tabela
    df_table = df_sorted[['Municipio', componente, 'adjusted_score', 'categoria_pt']].copy()
    df_table.columns = ['Município', nome_componente, 'Score TASM', 'Categoria']
    
    # Formatar números
    df_table[nome_componente] = df_table[nome_componente].apply(lambda x: f"{x:.3f}")
    df_table['Score TASM'] = df_table['Score TASM'].apply(lambda x: f"{x:.3f}")
    
    return df_table

def criar_comparacao_scores(df):
    """
    Cria gráfico comparando score original vs score ajustado
    
    Args:
        df (pd.DataFrame): DataFrame com dados
        
    Returns:
        go.Figure: Gráfico Plotly
    """
    # Ordenar por score ajustado
    df_sorted = df.sort_values('adjusted_score').reset_index(drop=True)
    
    # Selecionar amostra se houver muitos municípios
    if len(df_sorted) > 100:
        indices = np.linspace(0, len(df_sorted) - 1, 100, dtype=int)
        df_sample = df_sorted.iloc[indices]
    else:
        df_sample = df_sorted
    
    fig = go.Figure()
    
    # Score original
    fig.add_trace(go.Scatter(
        x=df_sample.index,
        y=df_sample['original_score'],
        mode='markers',
        name='Score Original',
        marker=dict(color='lightblue', size=5),
        hovertemplate='<b>%{customdata}</b><br>Original: %{y:.3f}<extra></extra>',
        customdata=df_sample['Municipio']
    ))
    
    # Score ajustado
    fig.add_trace(go.Scatter(
        x=df_sample.index,
        y=df_sample['adjusted_score'],
        mode='markers',
        name='Score Ajustado',
        marker=dict(color='darkblue', size=5),
        hovertemplate='<b>%{customdata}</b><br>Ajustado: %{y:.3f}<extra></extra>',
        customdata=df_sample['Municipio']
    ))
    
    fig.update_layout(
        title="Score Original vs Score Ajustado",
        xaxis_title="Municípios (ordenados por score ajustado)",
        yaxis_title="Score (0-1)",
        showlegend=True,
        plot_bgcolor='white',
        height=400,
        hovermode='closest'
    )
    
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
    
    return fig

def criar_analise_confianca(df):
    """
    Cria gráfico de distribuição do nível de confiança
    
    Args:
        df (pd.DataFrame): DataFrame com dados
        
    Returns:
        go.Figure: Gráfico Plotly
    """
    fig = go.Figure()
    
    fig.add_trace(go.Histogram(
        x=df['confidence_level'] * 100,  # Converter para percentual
        nbinsx=20,
        marker_color='orange',
        opacity=0.7,
        hovertemplate='<b>Confiança:</b> %{x:.1f}%<br><b>Municípios:</b> %{y}<extra></extra>'
    ))
    
    # Linha de média
    media = df['confidence_level'].mean() * 100
    fig.add_vline(
        x=media,
        line_dash="dash",
        line_color="red",
        annotation_text=f"Média: {media:.1f}%",
        annotation_position="top"
    )
    
    fig.update_layout(
        title="Distribuição do Nível de Confiança dos Dados",
        xaxis_title="Nível de Confiança (%)",
        yaxis_title="Número de Municípios",
        showlegend=False,
        plot_bgcolor='white',
        height=400
    )
    
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
    
    return fig