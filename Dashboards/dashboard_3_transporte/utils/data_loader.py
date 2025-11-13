"""
Módulo de Carregamento e Processamento de Dados TASM
Dashboard 3 - Qualidade do Transporte Público
"""

import pandas as pd
import numpy as np
from pathlib import Path
import streamlit as st

# Mapeamento de categorias EN -> PT
CATEGORIA_MAP = {
    'Excelente': 'Excelente',
    'Bom': 'Bom',
    'Regular': 'Regular',
    'Insuficiente': 'Insuficiente',
    'Crítico': 'Crítico'
}

@st.cache_data
def carregar_dados():
    """
    Carrega os dados TASM do arquivo CSV
    
    Returns:
        pd.DataFrame: DataFrame com os dados TASM
    """
    try:
        # Caminho base do projeto
        base_path = Path(__file__).parent.parent.parent.parent
        
        # Caminho para os dados TASM
        data_path = base_path / "Premissas" / "Transporte" / "TASM_Results" / "TASM_Accessibility_Scores.csv"
        
        # Verificar se o arquivo existe
        if not data_path.exists():
            st.error(f"Arquivo não encontrado: {data_path}")
            return pd.DataFrame()
        
        # Carregar dados
        df = pd.read_csv(data_path, encoding='utf-8')
        
        # Validar dados
        validar_dados(df)
        
        return df
        
    except Exception as e:
        st.error(f"Erro ao carregar dados: {str(e)}")
        return pd.DataFrame()

def validar_dados(df):
    """
    Valida a estrutura e conteúdo dos dados TASM
    
    Args:
        df (pd.DataFrame): DataFrame a ser validado
        
    Raises:
        ValueError: Se dados inválidos forem encontrados
    """
    # Colunas obrigatórias
    colunas_obrigatorias = [
        'Municipio',
        'adjusted_score',
        'original_score',
        'confidence_level',
        'geographic_adjustment',
        'demographic_adjustment',
        'accessibility_level',
        'infrastructure_score',
        'service_availability_score',
        'investment_indicators_score',
        'citizen_feedback_score'
    ]
    
    # Verificar se todas as colunas existem
    colunas_faltantes = set(colunas_obrigatorias) - set(df.columns)
    if colunas_faltantes:
        raise ValueError(f"Colunas faltantes no arquivo: {colunas_faltantes}")
    
    # Verificar valores nulos em colunas críticas
    colunas_criticas = ['Municipio', 'adjusted_score', 'accessibility_level']
    for col in colunas_criticas:
        if df[col].isnull().any():
            raise ValueError(f"Valores nulos encontrados na coluna crítica: {col}")
    
    # Verificar faixa de valores do score ajustado (deve ser 0-1)
    if (df['adjusted_score'] < 0).any() or (df['adjusted_score'] > 1).any():
        raise ValueError("Valores de adjusted_score fora da faixa permitida (0-1)")
    
    # Verificar se há municípios
    if len(df) == 0:
        raise ValueError("Nenhum município encontrado no arquivo")
    
    st.success(f"✅ Dados validados com sucesso! Total de municípios: {len(df)}")

def processar_dados(df):
    """
    Processa e enriquece os dados TASM
    
    Args:
        df (pd.DataFrame): DataFrame original
        
    Returns:
        pd.DataFrame: DataFrame processado
    """
    # Criar uma cópia para não modificar o original
    df_processed = df.copy()
    
    # Adicionar categoria em português
    df_processed['categoria_pt'] = df_processed['accessibility_level'].map(CATEGORIA_MAP)
    
    # Preencher categorias não mapeadas (caso existam)
    df_processed['categoria_pt'] = df_processed['categoria_pt'].fillna(df_processed['accessibility_level'])
    
    # Adicionar ranking baseado no score ajustado (1 = melhor)
    df_processed['tasm_rank'] = df_processed['adjusted_score'].rank(ascending=False, method='min')
    
    # Calcular percentil (0-100, onde 100 = melhor)
    df_processed['percentil'] = ((len(df_processed) - df_processed['tasm_rank'] + 1) / len(df_processed)) * 100
    
    # Converter níveis de confiança para numérico (se ainda não for)
    if df_processed['confidence_level'].dtype == 'object':
        df_processed['confidence_level'] = pd.to_numeric(df_processed['confidence_level'], errors='coerce')
    
    # Preencher valores NaN em confidence_level com 0.4 (valor padrão observado)
    df_processed['confidence_level'] = df_processed['confidence_level'].fillna(0.4)
    
    # Garantir que todos os scores de componentes sejam numéricos
    componentes = [
        'infrastructure_score',
        'service_availability_score',
        'investment_indicators_score',
        'citizen_feedback_score'
    ]
    
    for comp in componentes:
        df_processed[comp] = pd.to_numeric(df_processed[comp], errors='coerce').fillna(0)
    
    # Garantir que adjustments sejam numéricos
    df_processed['geographic_adjustment'] = pd.to_numeric(df_processed['geographic_adjustment'], errors='coerce').fillna(1.0)
    df_processed['demographic_adjustment'] = pd.to_numeric(df_processed['demographic_adjustment'], errors='coerce').fillna(1.0)
    
    # Ordenar por score (maior primeiro)
    df_processed = df_processed.sort_values('adjusted_score', ascending=False).reset_index(drop=True)
    
    return df_processed

def carregar_e_processar_dados():
    """
    Função principal que carrega e processa os dados TASM
    
    Returns:
        pd.DataFrame: DataFrame processado e pronto para uso
    """
    # Carregar dados
    df = carregar_dados()
    
    # Se não há dados, retornar DataFrame vazio
    if df.empty:
        return df
    
    # Processar dados
    df_processed = processar_dados(df)
    
    return df_processed

def obter_municipios_similares(df, municipio_data, n=10):
    """
    Encontra municípios com score TASM similar ao município selecionado
    
    Args:
        df (pd.DataFrame): DataFrame completo
        municipio_data (pd.Series): Dados do município de referência
        n (int): Número de municípios similares a retornar
        
    Returns:
        pd.DataFrame: DataFrame com municípios similares
    """
    # Criar cópia do dataframe
    df_copy = df.copy()
    
    # Obter score do município de referência
    score_referencia = municipio_data['adjusted_score']
    
    # Calcular diferença absoluta de score
    df_copy['diferenca'] = abs(df_copy['adjusted_score'] - score_referencia)
    
    # Remover o próprio município da lista
    df_copy = df_copy[df_copy['Municipio'] != municipio_data['Municipio']]
    
    # Ordenar por menor diferença e pegar os n primeiros
    municipios_similares = df_copy.nsmallest(n, 'diferenca')
    
    # Selecionar colunas relevantes
    colunas_retorno = [
        'Municipio',
        'adjusted_score',
        'tasm_rank',
        'categoria_pt',
        'diferenca'
    ]
    
    return municipios_similares[colunas_retorno]

def filtrar_dados(df, categorias_selecionadas, faixa_score):
    """
    Filtra os dados baseado em categorias e faixa de score
    
    Args:
        df (pd.DataFrame): DataFrame a ser filtrado
        categorias_selecionadas (list): Lista de categorias selecionadas
        faixa_score (tuple): Tupla (min, max) com faixa de score
        
    Returns:
        pd.DataFrame: DataFrame filtrado
    """
    # Criar cópia do dataframe
    df_filtered = df.copy()
    
    # Filtrar por categorias
    if categorias_selecionadas:
        df_filtered = df_filtered[df_filtered['categoria_pt'].isin(categorias_selecionadas)]
    
    # Filtrar por faixa de score
    score_min, score_max = faixa_score
    df_filtered = df_filtered[
        (df_filtered['adjusted_score'] >= score_min) &
        (df_filtered['adjusted_score'] <= score_max)
    ]
    
    return df_filtered

def obter_estatisticas_componente(df, componente):
    """
    Calcula estatísticas descritivas para um componente específico
    
    Args:
        df (pd.DataFrame): DataFrame com os dados
        componente (str): Nome da coluna do componente
        
    Returns:
        dict: Dicionário com estatísticas do componente
    """
    stats = {
        'mean': df[componente].mean(),
        'median': df[componente].median(),
        'std': df[componente].std(),
        'min': df[componente].min(),
        'max': df[componente].max(),
        'q25': df[componente].quantile(0.25),
        'q75': df[componente].quantile(0.75),
        'count_zero': (df[componente] == 0).sum(),
        'count_nonzero': (df[componente] > 0).sum(),
        'pct_nonzero': (df[componente] > 0).sum() / len(df) * 100
    }
    
    return stats

def obter_distribuicao_categorias(df):
    """
    Obtém a distribuição de municípios por categoria de acessibilidade
    
    Args:
        df (pd.DataFrame): DataFrame com os dados
        
    Returns:
        pd.DataFrame: DataFrame com contagem e percentual por categoria
    """
    distribuicao = df['categoria_pt'].value_counts().reset_index()
    distribuicao.columns = ['Categoria', 'Quantidade']
    distribuicao['Percentual'] = (distribuicao['Quantidade'] / len(df)) * 100
    
    # Ordenar por ordem lógica de categoria
    ordem_categorias = ['Excelente', 'Bom', 'Regular', 'Insuficiente', 'Crítico']
    distribuicao['ordem'] = distribuicao['Categoria'].apply(
        lambda x: ordem_categorias.index(x) if x in ordem_categorias else 999
    )
    distribuicao = distribuicao.sort_values('ordem').drop('ordem', axis=1)
    
    return distribuicao

def obter_correlacao_componentes(df):
    """
    Calcula a matriz de correlação entre os componentes TASM
    
    Args:
        df (pd.DataFrame): DataFrame com os dados
        
    Returns:
        pd.DataFrame: Matriz de correlação
    """
    componentes = [
        'infrastructure_score',
        'service_availability_score',
        'investment_indicators_score',
        'citizen_feedback_score'
    ]
    
    return df[componentes].corr()

def obter_top_municipios(df, n=10, by='adjusted_score', ascending=False):
    """
    Obtém os top N municípios ordenados por um critério
    
    Args:
        df (pd.DataFrame): DataFrame com os dados
        n (int): Número de municípios a retornar
        by (str): Coluna para ordenação
        ascending (bool): Se True, ordena do menor para maior
        
    Returns:
        pd.DataFrame: DataFrame com top N municípios
    """
    df_sorted = df.sort_values(by, ascending=ascending)
    return df_sorted.head(n)