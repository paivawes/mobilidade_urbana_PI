"""
Módulo para carregamento e processamento de dados de acessibilidade urbana

Funções:
    - carregar_dados: Carrega o CSV de acessibilidade dos municípios
    - validar_dados: Valida integridade dos dados carregados
"""

import pandas as pd
from pathlib import Path

def carregar_dados():
    """
    Carrega os dados de acessibilidade dos municípios
    
    Returns:
        pd.DataFrame: DataFrame com os dados de acessibilidade
    
    Raises:
        FileNotFoundError: Se o arquivo não for encontrado
        ValueError: Se os dados estiverem inválidos
    """
    # Caminho para o arquivo de dados
    base_path = Path(__file__).parent.parent.parent.parent
    data_path = base_path / "Premissas" / "Barreirias Urbanas" / "municipality_accessibility_scores.csv"
    
    try:
        # Carregar CSV
        df = pd.read_csv(data_path, encoding='utf-8')
        
        # Validar dados
        validar_dados(df)
        
        return df
        
    except FileNotFoundError:
        raise FileNotFoundError(
            f"Arquivo de dados não encontrado em: {data_path}\n"
            "Verifique se o arquivo 'municipality_accessibility_scores.csv' existe no diretório correto."
        )
    except Exception as e:
        raise Exception(f"Erro ao carregar dados: {str(e)}")

def validar_dados(df):
    """
    Valida a integridade dos dados carregados
    
    Args:
        df (pd.DataFrame): DataFrame a ser validado
    
    Raises:
        ValueError: Se os dados estiverem inválidos
    """
    # Colunas obrigatórias
    colunas_obrigatorias = [
        'municipality',
        'latitude',
        'longitude',
        'population',
        'raw_accessibility_score',
        'accessibility_score'
    ]
    
    # Verificar se todas as colunas obrigatórias existem
    colunas_faltantes = set(colunas_obrigatorias) - set(df.columns)
    if colunas_faltantes:
        raise ValueError(f"Colunas obrigatórias faltando: {colunas_faltantes}")
    
    # Verificar se há dados
    if len(df) == 0:
        raise ValueError("DataFrame está vazio")
    
    # Verificar valores nulos em colunas críticas
    for col in colunas_obrigatorias:
        if df[col].isnull().any():
            num_nulls = df[col].isnull().sum()
            raise ValueError(f"Coluna '{col}' contém {num_nulls} valores nulos")
    
    # Verificar faixas de valores
    if not (df['accessibility_score'] >= 0).all() or not (df['accessibility_score'] <= 100).all():
        raise ValueError("accessibility_score deve estar entre 0 e 100")
    
    if not (df['population'] > 0).all():
        raise ValueError("population deve ser maior que 0")
    
    print(f"✓ Dados validados com sucesso: {len(df)} municípios carregados")