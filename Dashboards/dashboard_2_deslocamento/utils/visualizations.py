"""
Módulo de visualizações para o Dashboard 2 - Mobilidade e Deslocamento
Contém funções para criar gráficos interativos usando Plotly
"""

import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np


# Paleta de cores para categorias UDAI
CORES_CATEGORIAS = {
    'Very Low': '#d32f2f',
    'Low': '#f57c00',
    'Medium': '#fbc02d',
    'High': '#689f38',
    'Very High': '#1976d2',
    'Muito Baixa': '#d32f2f',
    'Baixa': '#f57c00',
    'Média': '#fbc02d',
    'Alta': '#689f38',
    'Muito Alta': '#1976d2'
}

# Cores para componentes
CORES_COMPONENTES = {
    'Ferrovia': '#0d47a1',
    'Ônibus': '#2e7d32',
    'Transporte Especial': '#ef6c00',
    'Infraestrutura': '#6a1b9a'
}


def criar_mapa_udai(df):
    """
    Cria mapa geográfico com pontos coloridos por categoria UDAI
    
    Args:
        df (pd.DataFrame): DataFrame com os dados
        
    Returns:
        go.Figure: Figura do Plotly
    """
    # Mapear categorias para cores
    df_map = df.copy()
    df_map['cor'] = df_map['accessibility_category'].map(CORES_CATEGORIAS)
    
    # Criar texto de hover
    df_map['hover_text'] = df_map.apply(
        lambda row: f"<b>{row['municipality']}</b><br>" +
                   f"UDAI: {row['udai_score']:.2f}<br>" +
                   f"Categoria: {row.get('categoria_pt', row['accessibility_category'])}<br>" +
                   f"Ranking: {row['udai_rank']}º",
        axis=1
    )
    
    # Criar mapa de dispersão
    fig = go.Figure()
    
    # Adicionar pontos por categoria para ter legenda
    for categoria in df_map['accessibility_category'].unique():
        df_cat = df_map[df_map['accessibility_category'] == categoria]
        
        fig.add_trace(go.Scattergeo(
            lat=df_cat.get('latitude', None),  # Se houver dados de lat/lon
            lon=df_cat.get('longitude', None),
            text=df_cat['hover_text'],
            mode='markers',
            name=df_cat['categoria_pt'].iloc[0] if 'categoria_pt' in df_cat.columns else categoria,
            marker=dict(
                size=8,
                color=CORES_CATEGORIAS[categoria],
                line=dict(width=0.5, color='white')
            ),
            hovertemplate='%{text}<extra></extra>'
        ))
    
    # Configurar layout do mapa
    fig.update_geos(
        scope='south america',
        center=dict(lat=-23.5, lon=-47),
        projection_scale=8,
        showcountries=True,
        showland=True,
        landcolor='rgb(243, 243, 243)',
        coastlinecolor='rgb(204, 204, 204)',
    )
    
    fig.update_layout(
        title='Mapa de Acessibilidade ao Deslocamento (UDAI) - Estado de São Paulo',
        height=600,
        showlegend=True,
        legend=dict(
            title='Categoria',
            yanchor="top",
            y=0.99,
            xanchor="left",
            x=0.01
        )
    )
    
    return fig


def criar_histograma_udai(df):
    """
    Cria histograma de distribuição das pontuações UDAI
    
    Args:
        df (pd.DataFrame): DataFrame com os dados
        
    Returns:
        go.Figure: Figura do Plotly
    """
    fig = px.histogram(
        df,
        x='udai_score',
        nbins=30,
        title='Distribuição das Pontuações UDAI',
        labels={'udai_score': 'Pontuação UDAI', 'count': 'Número de Municípios'},
        color_discrete_sequence=['#1976d2']
    )
    
    # Adicionar linha vertical para a média
    media = df['udai_score'].mean()
    fig.add_vline(
        x=media,
        line_dash="dash",
        line_color="red",
        annotation_text=f"Média: {media:.2f}",
        annotation_position="top right"
    )
    
    fig.update_layout(
        xaxis_title="Pontuação UDAI",
        yaxis_title="Número de Municípios",
        showlegend=False,
        height=400
    )
    
    return fig


def criar_grafico_componentes_barras(municipio_data, media_estadual):
    """
    Cria gráfico de barras horizontais comparando componentes do município com a média
    
    Args:
        municipio_data (pd.Series): Dados do município
        media_estadual (dict): Médias estaduais dos componentes
        
    Returns:
        go.Figure: Figura do Plotly
    """
    componentes = ['Ferrovia', 'Ônibus', 'Transporte Especial', 'Infraestrutura']
    cols_municipio = ['rail_score', 'bus_score', 'special_transport_score', 'infrastructure_score']
    
    # Valores do município e médias
    valores_municipio = [municipio_data[col] for col in cols_municipio]
    valores_media = [media_estadual[col] for col in cols_municipio]
    
    fig = go.Figure()
    
    # Barras do município
    fig.add_trace(go.Bar(
        y=componentes,
        x=valores_municipio,
        name='Município',
        orientation='h',
        marker=dict(color=[CORES_COMPONENTES[c] for c in componentes]),
        text=[f'{v:.2f}' for v in valores_municipio],
        textposition='outside',
        hovertemplate='%{y}: %{x:.2f}<extra></extra>'
    ))
    
    # Linha de média estadual
    fig.add_trace(go.Scatter(
        y=componentes,
        x=valores_media,
        mode='markers+lines',
        name='Média Estadual',
        marker=dict(size=10, color='red', symbol='diamond'),
        line=dict(color='red', dash='dash'),
        hovertemplate='Média: %{x:.2f}<extra></extra>'
    ))
    
    fig.update_layout(
        title=f'Componentes UDAI - {municipio_data["municipality"]}',
        xaxis_title='Pontuação',
        yaxis_title='',
        height=400,
        showlegend=True,
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1)
    )
    
    return fig


def criar_radar_comparativo(municipio_data, media_estadual):
    """
    Cria gráfico radar comparando município com média estadual
    
    Args:
        municipio_data (pd.Series): Dados do município
        media_estadual (dict): Médias estaduais
        
    Returns:
        go.Figure: Figura do Plotly
    """
    categorias = ['Ferrovia', 'Ônibus', 'Transp. Especial', 'Infraestrutura']
    cols = ['rail_score', 'bus_score', 'special_transport_score', 'infrastructure_score']
    
    valores_municipio = [municipio_data[col] for col in cols]
    valores_media = [media_estadual[col] for col in cols]
    
    fig = go.Figure()
    
    # Radar do município
    fig.add_trace(go.Scatterpolar(
        r=valores_municipio,
        theta=categorias,
        fill='toself',
        name=municipio_data['municipality'],
        line=dict(color='#1976d2'),
        fillcolor='rgba(25, 118, 210, 0.3)'
    ))
    
    # Radar da média
    fig.add_trace(go.Scatterpolar(
        r=valores_media,
        theta=categorias,
        fill='toself',
        name='Média Estadual',
        line=dict(color='red', dash='dash'),
        fillcolor='rgba(255, 0, 0, 0.1)'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 10]
            )
        ),
        showlegend=True,
        title='Comparação de Componentes UDAI',
        height=450
    )
    
    return fig


def criar_grafico_ranking(df, n=20, ascending=False):
    """
    Cria gráfico de barras para ranking (top ou bottom)
    
    Args:
        df (pd.DataFrame): DataFrame com dados
        n (int): Número de municípios a mostrar
        ascending (bool): Se True, mostra os piores (bottom), se False, os melhores (top)
        
    Returns:
        go.Figure: Figura do Plotly
    """
    # Ordenar e selecionar n municípios
    df_sorted = df.sort_values('udai_score', ascending=ascending).head(n)
    
    # Mapear cores
    cores = [CORES_CATEGORIAS[cat] for cat in df_sorted['accessibility_category']]
    
    # Criar gráfico
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        y=df_sorted['municipality'],
        x=df_sorted['udai_score'],
        orientation='h',
        marker=dict(
            color=cores,
            line=dict(color='white', width=1)
        ),
        text=df_sorted['udai_score'].apply(lambda x: f'{x:.2f}'),
        textposition='outside',
        hovertemplate='<b>%{y}</b><br>UDAI: %{x:.2f}<extra></extra>'
    ))
    
    titulo = f'Top {n} Municípios com Melhor UDAI' if not ascending else f'Bottom {n} Municípios com Pior UDAI'
    
    fig.update_layout(
        title=titulo,
        xaxis_title='Pontuação UDAI',
        yaxis_title='',
        height=max(400, n * 25),
        showlegend=False,
        yaxis=dict(autorange="reversed" if not ascending else True)
    )
    
    return fig


def criar_boxplot_comparacao(df, grupo_col, grupo_labels=None):
    """
    Cria box plot comparando grupos
    
    Args:
        df (pd.DataFrame): DataFrame com dados
        grupo_col (str): Coluna usada para agrupar
        grupo_labels (dict): Dicionário com labels para os grupos
        
    Returns:
        go.Figure: Figura do Plotly
    """
    fig = go.Figure()
    
    # Obter valores únicos do grupo
    grupos = df[grupo_col].unique()
    
    for grupo in grupos:
        df_grupo = df[df[grupo_col] == grupo]
        label = grupo_labels.get(grupo, str(grupo)) if grupo_labels else str(grupo)
        
        fig.add_trace(go.Box(
            y=df_grupo['udai_score'],
            name=label,
            boxmean='sd',
            marker=dict(color='#1976d2')
        ))
    
    fig.update_layout(
        title=f'Distribuição UDAI por {grupo_col}',
        yaxis_title='Pontuação UDAI',
        xaxis_title='',
        height=500,
        showlegend=False
    )
    
    return fig


def criar_scatter_componentes(df, componente_x, componente_y, labels):
    """
    Cria scatter plot comparando dois componentes
    
    Args:
        df (pd.DataFrame): DataFrame com dados
        componente_x (str): Coluna para eixo X
        componente_y (str): Coluna para eixo Y
        labels (dict): Labels para os eixos
        
    Returns:
        go.Figure: Figura do Plotly
    """
    # Mapear cores por categoria
    df_plot = df.copy()
    df_plot['cor'] = df_plot['accessibility_category'].map(CORES_CATEGORIAS)
    
    fig = go.Figure()
    
    # Adicionar pontos por categoria
    for categoria in df_plot['accessibility_category'].unique():
        df_cat = df_plot[df_plot['accessibility_category'] == categoria]
        
        fig.add_trace(go.Scatter(
            x=df_cat[componente_x],
            y=df_cat[componente_y],
            mode='markers',
            name=df_cat.get('categoria_pt', pd.Series([categoria])).iloc[0] if len(df_cat) > 0 else categoria,
            marker=dict(
                size=8,
                color=CORES_CATEGORIAS[categoria],
                opacity=0.7,
                line=dict(width=0.5, color='white')
            ),
            text=df_cat['municipality'],
            hovertemplate='<b>%{text}</b><br>' +
                         f'{labels["x"]}: %{{x:.2f}}<br>' +
                         f'{labels["y"]}: %{{y:.2f}}<extra></extra>'
        ))
    
    fig.update_layout(
        title=f'{labels["y"]} vs {labels["x"]}',
        xaxis_title=labels['x'],
        yaxis_title=labels['y'],
        height=500,
        showlegend=True,
        legend=dict(title='Categoria')
    )
    
    return fig


def criar_distribuicao_componente(df, componente_col, componente_nome):
    """
    Cria histograma da distribuição de um componente específico
    
    Args:
        df (pd.DataFrame): DataFrame com dados
        componente_col (str): Coluna do componente
        componente_nome (str): Nome do componente para exibição
        
    Returns:
        go.Figure: Figura do Plotly
    """
    cor = CORES_COMPONENTES.get(componente_nome, '#1976d2')
    
    fig = px.histogram(
        df,
        x=componente_col,
        nbins=25,
        title=f'Distribuição - {componente_nome}',
        labels={componente_col: 'Pontuação', 'count': 'Número de Municípios'},
        color_discrete_sequence=[cor]
    )
    
    # Adicionar média
    media = df[componente_col].mean()
    fig.add_vline(
        x=media,
        line_dash="dash",
        line_color="red",
        annotation_text=f"Média: {media:.2f}",
        annotation_position="top right"
    )
    
    fig.update_layout(
        xaxis_title=f'Pontuação {componente_nome}',
        yaxis_title='Número de Municípios',
        showlegend=False,
        height=400
    )
    
    return fig


def criar_tabela_ranking_componente(df, componente_col, componente_nome, n=5):
    """
    Cria tabela com top N municípios de um componente
    
    Args:
        df (pd.DataFrame): DataFrame com dados
        componente_col (str): Coluna do componente
        componente_nome (str): Nome do componente
        n (int): Número de municípios
        
    Returns:
        pd.DataFrame: DataFrame formatado para exibição
    """
    df_top = df.nlargest(n, componente_col)[['municipality', componente_col, 'udai_score']].copy()
    df_top.columns = ['Município', componente_nome, 'UDAI Total']
    df_top = df_top.round(2)
    df_top.insert(0, 'Rank', range(1, len(df_top) + 1))
    
    return df_top


def criar_mapa_calor_categorias(df):
    """
    Cria visualização de mapa de calor por categorias
    
    Args:
        df (pd.DataFrame): DataFrame com dados
        
    Returns:
        go.Figure: Figura do Plotly
    """
    # Contar municípios por categoria
    categoria_counts = df['categoria_pt'].value_counts() if 'categoria_pt' in df.columns else df['accessibility_category'].value_counts()
    
    # Ordenar categorias
    ordem_categorias = ['Muito Baixa', 'Baixa', 'Média', 'Alta', 'Muito Alta']
    categoria_counts = categoria_counts.reindex([c for c in ordem_categorias if c in categoria_counts.index])
    
    # Cores correspondentes
    cores = [CORES_CATEGORIAS.get(cat, '#cccccc') for cat in categoria_counts.index]
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=categoria_counts.index,
        y=categoria_counts.values,
        marker=dict(color=cores, line=dict(color='white', width=2)),
        text=categoria_counts.values,
        textposition='outside',
        hovertemplate='<b>%{x}</b><br>Municípios: %{y}<extra></extra>'
    ))
    
    fig.update_layout(
        title='Distribuição de Municípios por Categoria UDAI',
        xaxis_title='Categoria',
        yaxis_title='Número de Municípios',
        height=450,
        showlegend=False
    )
    
    return fig