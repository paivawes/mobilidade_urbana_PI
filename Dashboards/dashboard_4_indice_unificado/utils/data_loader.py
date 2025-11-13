"""
Módulo de Carregamento de Dados do Índice Unificado
Dashboard 4 - Integração das 3 Premissas
"""

import pandas as pd
import numpy as np
from pathlib import Path
import streamlit as st
import sys

# Adicionar diretório ml ao path
sys.path.append(str(Path(__file__).parent.parent))

from ml.ml_model import pipeline_ml_completo

@st.cache_data
def carregar_dados_barreiras():
    """
    Carrega dados de Barreiras Urbanas (Premissa 1)
    
    Returns:
        pd.DataFrame: Dados de barreiras urbanas
    """
    try:
        base_path = Path(__file__).parent.parent.parent.parent
        data_path = base_path / "Premissas" / "Barreirias Urbanas" / "municipality_accessibility_scores.csv"
        
        if not data_path.exists():
            st.error(f"Arquivo não encontrado: {data_path}")
            return pd.DataFrame()
        
        df = pd.read_csv(data_path, encoding='utf-8')
        return df
        
    except Exception as e:
        st.error(f"Erro ao carregar dados de Barreiras Urbanas: {str(e)}")
        return pd.DataFrame()

@st.cache_data
def carregar_dados_udai():
    """
    Carrega dados de Deslocamento/UDAI (Premissa 2)
    
    Returns:
        pd.DataFrame: Dados UDAI
    """
    try:
        base_path = Path(__file__).parent.parent.parent.parent
        data_path = base_path / "Premissas" / "Deslocamento" / "Indice_Acessibilidade_Deslocamento_Final.csv"
        
        if not data_path.exists():
            st.error(f"Arquivo não encontrado: {data_path}")
            return pd.DataFrame()
        
        df = pd.read_csv(data_path, encoding='utf-8')
        return df
        
    except Exception as e:
        st.error(f"Erro ao carregar dados UDAI: {str(e)}")
        return pd.DataFrame()

@st.cache_data
def carregar_dados_tasm():
    """
    Carrega dados de Transporte/TASM (Premissa 3)
    
    Returns:
        pd.DataFrame: Dados TASM
    """
    try:
        base_path = Path(__file__).parent.parent.parent.parent
        data_path = base_path / "Premissas" / "Transporte" / "TASM_Results" / "TASM_Accessibility_Scores.csv"
        
        if not data_path.exists():
            st.error(f"Arquivo não encontrado: {data_path}")
            return pd.DataFrame()
        
        df = pd.read_csv(data_path, encoding='utf-8')
        return df
        
    except Exception as e:
        st.error(f"Erro ao carregar dados TASM: {str(e)}")
        return pd.DataFrame()

@st.cache_data
def carregar_e_processar_dados_unificados():
    """
    Carrega todas as premissas e processa com Machine Learning
    
    Returns:
        dict: Dicionário com todos os dados processados
    """
    # Carregar dados das 3 premissas
    df_barreiras = carregar_dados_barreiras()
    df_udai = carregar_dados_udai()
    df_tasm = carregar_dados_tasm()
    
    # Verificar se todos os dados foram carregados
    if df_barreiras.empty or df_udai.empty or df_tasm.empty:
        st.error("❌ Erro ao carregar um ou mais conjuntos de dados!")
        return None
    
    # Aplicar pipeline de Machine Learning
    resultados_ml = pipeline_ml_completo(df_barreiras, df_udai, df_tasm)
    
    # Adicionar DataFrames originais para referência
    resultados_ml['df_barreiras_original'] = df_barreiras
    resultados_ml['df_udai_original'] = df_udai
    resultados_ml['df_tasm_original'] = df_tasm
    
    return resultados_ml

def filtrar_dados(df, categorias_selecionadas, faixa_indice):
    """
    Filtra dados baseado em categorias e faixa de índice
    
    Args:
        df (pd.DataFrame): DataFrame a ser filtrado
        categorias_selecionadas (list): Lista de categorias selecionadas
        faixa_indice (tuple): Tupla (min, max) com faixa de índice
        
    Returns:
        pd.DataFrame: DataFrame filtrado
    """
    df_filtered = df.copy()
    
    # Filtrar por categorias
    if categorias_selecionadas:
        df_filtered = df_filtered[df_filtered['categoria'].isin(categorias_selecionadas)]
    
    # Filtrar por faixa de índice
    indice_min, indice_max = faixa_indice
    df_filtered = df_filtered[
        (df_filtered['indice_unificado'] >= indice_min) &
        (df_filtered['indice_unificado'] <= indice_max)
    ]
    
    return df_filtered

def obter_municipio_por_nome(df, nome_municipio):
    """
    Obtém dados completos de um município específico
    
    Args:
        df (pd.DataFrame): DataFrame completo
        nome_municipio (str): Nome do município
        
    Returns:
        pd.Series: Dados do município
    """
    municipio_data = df[df['municipio'] == nome_municipio]
    
    if municipio_data.empty:
        return None
    
    return municipio_data.iloc[0]

def obter_municipios_similares(df, municipio_data, n=10):
    """
    Encontra municípios com índice similar
    
    Args:
        df (pd.DataFrame): DataFrame completo
        municipio_data (pd.Series): Dados do município de referência
        n (int): Número de municípios a retornar
        
    Returns:
        pd.DataFrame: Municípios similares
    """
    df_copy = df.copy()
    
    # Calcular diferença de índice
    indice_ref = municipio_data['indice_unificado']
    df_copy['diferenca'] = abs(df_copy['indice_unificado'] - indice_ref)
    
    # Remover o próprio município
    df_copy = df_copy[df_copy['municipio'] != municipio_data['municipio']]
    
    # Pegar os n mais similares
    similares = df_copy.nsmallest(n, 'diferenca')
    
    return similares[[
        'municipio', 'indice_unificado', 'categoria', 'ranking',
        'score_barreiras', 'score_udai', 'score_tasm', 'diferenca'
    ]]

def obter_top_municipios(df, n=20, ascending=False):
    """
    Obtém top N municípios ordenados por índice
    
    Args:
        df (pd.DataFrame): DataFrame completo
        n (int): Número de municípios
        ascending (bool): Se True, piores; se False, melhores
        
    Returns:
        pd.DataFrame: Top N municípios
    """
    df_sorted = df.sort_values('indice_unificado', ascending=ascending)
    return df_sorted.head(n)

def obter_estatisticas_por_categoria(df):
    """
    Calcula estatísticas descritivas por categoria
    
    Args:
        df (pd.DataFrame): DataFrame completo
        
    Returns:
        pd.DataFrame: Estatísticas por categoria
    """
    stats = df.groupby('categoria').agg({
        'municipio': 'count',
        'indice_unificado': ['mean', 'min', 'max', 'std'],
        'score_barreiras': 'mean',
        'score_udai': 'mean',
        'score_tasm': 'mean'
    }).round(2)
    
    stats.columns = [
        'Quantidade', 'Índice Médio', 'Índice Mín', 'Índice Máx', 'Desvio Padrão',
        'Barreiras Médio', 'UDAI Médio', 'TASM Médio'
    ]
    
    # Adicionar percentual
    stats['Percentual'] = (stats['Quantidade'] / len(df) * 100).round(1)
    
    # Reordenar categorias
    ordem_categorias = ['Excelente', 'Bom', 'Regular', 'Insuficiente', 'Crítico']
    stats = stats.reindex([cat for cat in ordem_categorias if cat in stats.index])
    
    return stats

def obter_analise_premissas(df):
    """
    Analisa contribuição de cada premissa
    
    Args:
        df (pd.DataFrame): DataFrame completo
        
    Returns:
        dict: Análise de cada premissa
    """
    analise = {
        'barreiras_urbanas': {
            'media': df['score_barreiras'].mean(),
            'desvio': df['score_barreiras'].std(),
            'min': df['score_barreiras'].min(),
            'max': df['score_barreiras'].max(),
            'percentual_critico': (df['score_barreiras'] < 40).sum() / len(df) * 100
        },
        'deslocamento_udai': {
            'media': df['score_udai'].mean(),
            'desvio': df['score_udai'].std(),
            'min': df['score_udai'].min(),
            'max': df['score_udai'].max(),
            'percentual_critico': (df['score_udai'] < 40).sum() / len(df) * 100
        },
        'transporte_tasm': {
            'media': df['score_tasm'].mean(),
            'desvio': df['score_tasm'].std(),
            'min': df['score_tasm'].min(),
            'max': df['score_tasm'].max(),
            'percentual_critico': (df['score_tasm'] < 40).sum() / len(df) * 100
        }
    }
    
    return analise

def calcular_correlacoes(df):
    """
    Calcula matriz de correlação entre as premissas
    
    Args:
        df (pd.DataFrame): DataFrame completo
        
    Returns:
        pd.DataFrame: Matriz de correlação
    """
    colunas = ['score_barreiras', 'score_udai', 'score_tasm', 'indice_unificado']
    corr_matrix = df[colunas].corr()
    
    # Renomear para português
    corr_matrix.columns = ['Barreiras', 'UDAI', 'TASM', 'Índice Unificado']
    corr_matrix.index = ['Barreiras', 'UDAI', 'TASM', 'Índice Unificado']
    
    return corr_matrix

def obter_municipios_por_cluster(df, cluster_id):
    """
    Obtém todos os municípios de um cluster específico
    
    Args:
        df (pd.DataFrame): DataFrame completo
        cluster_id (int): ID do cluster (0-4)
        
    Returns:
        pd.DataFrame: Municípios do cluster
    """
    return df[df['cluster_ordenado'] == cluster_id].sort_values(
        'indice_unificado', 
        ascending=False
    )

def calcular_gap_analysis(municipio_data):
    """
    Calcula análise de gaps (lacunas) do município
    
    Args:
        municipio_data (pd.Series): Dados do município
        
    Returns:
        dict: Análise de gaps
    """
    # Score ideal = 100
    ideal = 100
    
    gaps = {
        'gap_total': ideal - municipio_data['indice_unificado'],
        'gap_barreiras': ideal - municipio_data['score_barreiras'],
        'gap_udai': ideal - municipio_data['score_udai'],
        'gap_tasm': ideal - municipio_data['score_tasm'],
        'maior_gap': None,
        'menor_gap': None
    }
    
    # Identificar maior e menor gap
    gaps_premissas = {
        'Barreiras Urbanas': gaps['gap_barreiras'],
        'Mobilidade (UDAI)': gaps['gap_udai'],
        'Transporte (TASM)': gaps['gap_tasm']
    }
    
    gaps['maior_gap'] = max(gaps_premissas, key=gaps_premissas.get)
    gaps['menor_gap'] = min(gaps_premissas, key=gaps_premissas.get)
    
    return gaps