"""
Módulo de carregamento e processamento de dados do UDAI
Dashboard 2 - Mobilidade e Deslocamento nas Cidades
"""

import pandas as pd
import numpy as np
from pathlib import Path


def carregar_dados():
    """
    Carrega os dados do Índice de Acessibilidade ao Deslocamento (UDAI)
    
    Returns:
        pd.DataFrame: DataFrame com os dados do UDAI
    """
    # Caminho relativo ao arquivo CSV
    base_path = Path(__file__).parent.parent.parent.parent
    data_path = base_path / "Premissas" / "Deslocamento" / "Indice_Acessibilidade_Deslocamento_Final.csv"
    
    # Carregar dados
    df = pd.read_csv(data_path, encoding='utf-8')
    
    # Validar dados
    validar_dados(df)
    
    return df


def validar_dados(df):
    """
    Valida a integridade dos dados carregados
    
    Args:
        df (pd.DataFrame): DataFrame a ser validado
        
    Raises:
        ValueError: Se houver problemas com os dados
    """
    # Colunas obrigatórias
    colunas_necessarias = [
        'municipality_id', 'municipality', 'udai_score', 'udai_rank',
        'accessibility_category', 'rail_score', 'bus_score',
        'special_transport_score', 'infrastructure_score',
        'has_rail_transport', 'is_metropolitan', 'is_coastal'
    ]
    
    # Verificar se todas as colunas existem
    for coluna in colunas_necessarias:
        if coluna not in df.columns:
            raise ValueError(f"Coluna obrigatória ausente: {coluna}")
    
    # Verificar valores nulos nas colunas principais
    if df['municipality'].isnull().any():
        raise ValueError("Há valores nulos na coluna 'municipality'")
    
    if df['udai_score'].isnull().any():
        raise ValueError("Há valores nulos na coluna 'udai_score'")
    
    # Verificar faixa de valores do UDAI (0-10)
    if not df['udai_score'].between(0, 10).all():
        raise ValueError("Valores de 'udai_score' fora da faixa 0-10")
    
    # Verificar se há IDs duplicados
    if df['municipality_id'].duplicated().any():
        raise ValueError("IDs de municípios duplicados encontrados")


def processar_dados(df):
    """
    Processa e enriquece os dados do UDAI
    
    Args:
        df (pd.DataFrame): DataFrame original
        
    Returns:
        pd.DataFrame: DataFrame processado
    """
    # Criar cópia para não modificar o original
    df_processed = df.copy()
    
    # Adicionar categoria em português
    categoria_map = {
        'Very Low': 'Muito Baixa',
        'Low': 'Baixa',
        'Medium': 'Média',
        'High': 'Alta',
        'Very High': 'Muito Alta'
    }
    df_processed['categoria_pt'] = df_processed['accessibility_category'].map(categoria_map)
    
    # Calcular percentil relativo
    df_processed['percentil'] = df_processed['udai_rank'].apply(
        lambda x: round(100 - (x / len(df_processed) * 100), 2)
    )
    
    # Criar flag de características especiais
    df_processed['tem_ferrovia'] = df_processed['has_rail_transport'].astype(bool)
    df_processed['eh_metropolitano'] = df_processed['is_metropolitan'].astype(bool)
    df_processed['eh_costeiro'] = df_processed['is_coastal'].astype(bool)
    
    # Arredondar scores para 2 casas decimais
    score_cols = ['udai_score', 'rail_score', 'bus_score', 
                  'special_transport_score', 'infrastructure_score']
    for col in score_cols:
        if col in df_processed.columns:
            df_processed[col] = df_processed[col].round(2)
    
    return df_processed


def obter_estatisticas_gerais(df):
    """
    Calcula estatísticas gerais dos dados
    
    Args:
        df (pd.DataFrame): DataFrame com dados do UDAI
        
    Returns:
        dict: Dicionário com estatísticas
    """
    stats = {
        'total_municipios': len(df),
        'media_udai': df['udai_score'].mean(),
        'mediana_udai': df['udai_score'].median(),
        'desvio_padrao': df['udai_score'].std(),
        'min_udai': df['udai_score'].min(),
        'max_udai': df['udai_score'].max(),
        'municipios_com_ferrovia': df['has_rail_transport'].sum(),
        'municipios_metropolitanos': df['is_metropolitan'].sum(),
        'municipios_costeiros': df['is_coastal'].sum(),
    }
    
    # Distribuição por categoria
    categoria_dist = df['accessibility_category'].value_counts().to_dict()
    stats['distribuicao_categorias'] = categoria_dist
    
    return stats


def filtrar_dados(df, categorias=None, metropolitano=None, ferrovia=None, costeiro=None):
    """
    Filtra o DataFrame com base nos critérios fornecidos
    
    Args:
        df (pd.DataFrame): DataFrame a ser filtrado
        categorias (list): Lista de categorias para filtrar
        metropolitano (bool): Filtrar por status metropolitano
        ferrovia (bool): Filtrar por presença de ferrovia
        costeiro (bool): Filtrar por status costeiro
        
    Returns:
        pd.DataFrame: DataFrame filtrado
    """
    df_filtered = df.copy()
    
    # Filtrar por categorias
    if categorias and len(categorias) > 0:
        df_filtered = df_filtered[df_filtered['accessibility_category'].isin(categorias)]
    
    # Filtrar por status metropolitano
    if metropolitano is not None:
        df_filtered = df_filtered[df_filtered['is_metropolitan'] == (1 if metropolitano else 0)]
    
    # Filtrar por presença de ferrovia
    if ferrovia is not None:
        df_filtered = df_filtered[df_filtered['has_rail_transport'] == (1 if ferrovia else 0)]
    
    # Filtrar por status costeiro
    if costeiro is not None:
        df_filtered = df_filtered[df_filtered['is_coastal'] == (1 if costeiro else 0)]
    
    return df_filtered


def buscar_municipio(df, nome_municipio):
    """
    Busca um município específico no DataFrame
    
    Args:
        df (pd.DataFrame): DataFrame com dados
        nome_municipio (str): Nome do município
        
    Returns:
        pd.Series or None: Dados do município ou None se não encontrado
    """
    resultado = df[df['municipality'].str.lower() == nome_municipio.lower()]
    
    if len(resultado) > 0:
        return resultado.iloc[0]
    return None


def obter_municipios_similares(df, municipio_data, n=10):
    """
    Encontra municípios com pontuação similar
    
    Args:
        df (pd.DataFrame): DataFrame com todos os municípios
        municipio_data (pd.Series): Dados do município de referência
        n (int): Número de municípios similares a retornar
        
    Returns:
        pd.DataFrame: DataFrame com municípios similares
    """
    score_referencia = municipio_data['udai_score']
    
    # Calcular diferença absoluta
    df_copy = df.copy()
    df_copy['diferenca'] = abs(df_copy['udai_score'] - score_referencia)
    
    # Remover o próprio município
    df_copy = df_copy[df_copy['municipality_id'] != municipio_data['municipality_id']]
    
    # Ordenar por diferença e pegar os n primeiros
    similares = df_copy.nsmallest(n, 'diferenca')[
        ['municipality', 'udai_score', 'accessibility_category']
    ]
    
    return similares