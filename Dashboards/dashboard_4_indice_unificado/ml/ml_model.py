"""
Módulo de Machine Learning para o Índice de Acessibilidade Unificado
Dashboard 4 - Combinação das 3 Premissas

Este módulo implementa:
- Normalização e combinação de scores
- PCA (Principal Component Analysis) para redução de dimensionalidade
- K-Means Clustering para categorização
- Cálculo do Índice de Acessibilidade Unificado
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, MinMaxScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, davies_bouldin_score
import warnings

warnings.filterwarnings('ignore')

# Pesos das premissas (conforme requisito)
PESOS_PREMISSAS = {
    'barreiras_urbanas': 0.35,    # 35%
    'deslocamento_udai': 0.35,     # 35%
    'transporte_tasm': 0.30        # 30%
}

# Mapeamento de categorias
CATEGORIAS_INDICE = {
    0: 'Excelente',
    1: 'Bom',
    2: 'Regular',
    3: 'Insuficiente',
    4: 'Crítico'
}

def normalizar_scores(df_barreiras, df_udai, df_tasm):
    """
    Normaliza todos os scores para escala 0-100
    
    Args:
        df_barreiras (pd.DataFrame): Dados de barreiras urbanas (0-100)
        df_udai (pd.DataFrame): Dados UDAI (0-10)
        df_tasm (pd.DataFrame): Dados TASM (0-1)
        
    Returns:
        pd.DataFrame: DataFrame com scores normalizados
    """
    # Criar DataFrame base com municípios comuns
    municipios_comuns = set(df_barreiras['municipality']) & \
                        set(df_udai['municipality']) & \
                        set(df_tasm['Municipio'])
    
    # Criar DataFrame unificado
    df_unified = pd.DataFrame({
        'municipio': list(municipios_comuns)
    })
    
    # Adicionar scores normalizados (0-100)
    # Barreiras já está em 0-100
    df_unified = df_unified.merge(
        df_barreiras[['municipality', 'accessibility_score']].rename(
            columns={'municipality': 'municipio', 'accessibility_score': 'score_barreiras'}
        ),
        on='municipio',
        how='left'
    )
    
    # UDAI: 0-10 → 0-100 (multiplicar por 10)
    df_udai_norm = df_udai[['municipality', 'udai_score']].copy()
    df_udai_norm['score_udai'] = df_udai_norm['udai_score'] * 10
    df_unified = df_unified.merge(
        df_udai_norm[['municipality', 'score_udai']].rename(
            columns={'municipality': 'municipio'}
        ),
        on='municipio',
        how='left'
    )
    
    # TASM: 0-1 → 0-100 (multiplicar por 100)
    df_tasm_norm = df_tasm[['Municipio', 'adjusted_score']].copy()
    df_tasm_norm['score_tasm'] = df_tasm_norm['adjusted_score'] * 100
    df_unified = df_unified.merge(
        df_tasm_norm[['Municipio', 'score_tasm']].rename(
            columns={'Municipio': 'municipio'}
        ),
        on='municipio',
        how='left'
    )
    
    # Preencher valores faltantes com média
    df_unified['score_barreiras'] = df_unified['score_barreiras'].fillna(
        df_unified['score_barreiras'].mean()
    )
    df_unified['score_udai'] = df_unified['score_udai'].fillna(
        df_unified['score_udai'].mean()
    )
    df_unified['score_tasm'] = df_unified['score_tasm'].fillna(
        df_unified['score_tasm'].mean()
    )
    
    return df_unified

def calcular_indice_unificado(df_normalized):
    """
    Calcula o Índice de Acessibilidade Unificado usando os pesos definidos
    
    Args:
        df_normalized (pd.DataFrame): DataFrame com scores normalizados
        
    Returns:
        pd.DataFrame: DataFrame com índice unificado
    """
    df_result = df_normalized.copy()
    
    # Calcular índice ponderado
    df_result['indice_unificado'] = (
        df_result['score_barreiras'] * PESOS_PREMISSAS['barreiras_urbanas'] +
        df_result['score_udai'] * PESOS_PREMISSAS['deslocamento_udai'] +
        df_result['score_tasm'] * PESOS_PREMISSAS['transporte_tasm']
    )
    
    # Garantir que está entre 0-100
    df_result['indice_unificado'] = df_result['indice_unificado'].clip(0, 100)
    
    # Calcular ranking
    df_result['ranking'] = df_result['indice_unificado'].rank(
        ascending=False, 
        method='min'
    ).astype(int)
    
    # Calcular percentil
    df_result['percentil'] = (
        (len(df_result) - df_result['ranking'] + 1) / len(df_result)
    ) * 100
    
    return df_result

def aplicar_pca(df_with_index, n_components=2):
    """
    Aplica PCA (Principal Component Analysis) para redução de dimensionalidade
    
    Args:
        df_with_index (pd.DataFrame): DataFrame com índice e scores
        n_components (int): Número de componentes principais
        
    Returns:
        tuple: (DataFrame com componentes PCA, objeto PCA, variância explicada)
    """
    # Selecionar features para PCA
    features = ['score_barreiras', 'score_udai', 'score_tasm']
    X = df_with_index[features].values
    
    # Padronizar dados
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Aplicar PCA
    pca = PCA(n_components=n_components)
    X_pca = pca.fit_transform(X_scaled)
    
    # Adicionar componentes ao DataFrame
    df_result = df_with_index.copy()
    for i in range(n_components):
        df_result[f'pca_component_{i+1}'] = X_pca[:, i]
    
    # Calcular variância explicada
    variance_explained = pca.explained_variance_ratio_
    
    return df_result, pca, variance_explained

def aplicar_kmeans(df_with_pca, n_clusters=5):
    """
    Aplica K-Means Clustering para categorização automática
    
    Args:
        df_with_pca (pd.DataFrame): DataFrame com componentes PCA
        n_clusters (int): Número de clusters (categorias)
        
    Returns:
        tuple: (DataFrame com clusters, objeto KMeans, métricas de qualidade)
    """
    # Selecionar features para clustering
    features_clustering = ['indice_unificado', 'pca_component_1', 'pca_component_2']
    X = df_with_pca[features_clustering].values
    
    # Padronizar dados
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Aplicar K-Means
    kmeans = KMeans(
        n_clusters=n_clusters,
        init='k-means++',
        n_init=10,
        max_iter=300,
        random_state=42
    )
    clusters = kmeans.fit_predict(X_scaled)
    
    # Adicionar clusters ao DataFrame
    df_result = df_with_pca.copy()
    df_result['cluster'] = clusters
    
    # Ordenar clusters por índice médio (0 = melhor, 4 = pior)
    cluster_means = df_result.groupby('cluster')['indice_unificado'].mean().sort_values(ascending=False)
    cluster_mapping = {old: new for new, old in enumerate(cluster_means.index)}
    df_result['cluster_ordenado'] = df_result['cluster'].map(cluster_mapping)
    
    # Mapear para categorias
    df_result['categoria'] = df_result['cluster_ordenado'].map(CATEGORIAS_INDICE)
    
    # Calcular métricas de qualidade
    silhouette = silhouette_score(X_scaled, clusters)
    davies_bouldin = davies_bouldin_score(X_scaled, clusters)
    
    metricas = {
        'silhouette_score': silhouette,
        'davies_bouldin_score': davies_bouldin,
        'inertia': kmeans.inertia_
    }
    
    return df_result, kmeans, metricas

def pipeline_ml_completo(df_barreiras, df_udai, df_tasm):
    """
    Pipeline completo de Machine Learning
    
    Args:
        df_barreiras (pd.DataFrame): Dados de barreiras urbanas
        df_udai (pd.DataFrame): Dados UDAI
        df_tasm (pd.DataFrame): Dados TASM
        
    Returns:
        dict: Dicionário com todos os resultados do pipeline
    """
    # 1. Normalizar scores
    df_normalized = normalizar_scores(df_barreiras, df_udai, df_tasm)
    
    # 2. Calcular índice unificado
    df_with_index = calcular_indice_unificado(df_normalized)
    
    # 3. Aplicar PCA
    df_with_pca, pca_model, variance_explained = aplicar_pca(df_with_index)
    
    # 4. Aplicar K-Means
    df_final, kmeans_model, metricas_kmeans = aplicar_kmeans(df_with_pca)
    
    # 5. Adicionar informações extras
    df_final = adicionar_informacoes_extras(df_final, df_barreiras, df_udai, df_tasm)
    
    # Retornar tudo
    return {
        'df_final': df_final,
        'pca_model': pca_model,
        'kmeans_model': kmeans_model,
        'variance_explained': variance_explained,
        'metricas_kmeans': metricas_kmeans,
        'pesos_premissas': PESOS_PREMISSAS
    }

def adicionar_informacoes_extras(df_final, df_barreiras, df_udai, df_tasm):
    """
    Adiciona informações extras de contexto ao DataFrame final
    
    Args:
        df_final (pd.DataFrame): DataFrame com resultados do ML
        df_barreiras, df_udai, df_tasm: DataFrames originais
        
    Returns:
        pd.DataFrame: DataFrame enriquecido
    """
    df_result = df_final.copy()
    
    # Adicionar categorias originais de cada premissa (apenas as que existem)
    
    # UDAI - tem coluna accessibility_category
    if 'accessibility_category' in df_udai.columns:
        df_udai_cat = df_udai[['municipality', 'accessibility_category']].rename(
            columns={'municipality': 'municipio', 'accessibility_category': 'categoria_udai'}
        )
        df_result = df_result.merge(df_udai_cat, on='municipio', how='left')
    
    # TASM - tem coluna accessibility_level
    if 'accessibility_level' in df_tasm.columns:
        df_tasm_cat = df_tasm[['Municipio', 'accessibility_level']].rename(
            columns={'Municipio': 'municipio', 'accessibility_level': 'categoria_tasm'}
        )
        df_result = df_result.merge(df_tasm_cat, on='municipio', how='left')
    
    # Adicionar faixa populacional (se disponível)
    if 'population' in df_barreiras.columns:
        df_pop = df_barreiras[['municipality', 'population']].rename(
            columns={'municipality': 'municipio', 'population': 'populacao'}
        )
        df_result = df_result.merge(df_pop, on='municipio', how='left')
    
    # Identificar pontos fortes e fracos
    df_result['ponto_forte'] = df_result.apply(identificar_ponto_forte, axis=1)
    df_result['ponto_fraco'] = df_result.apply(identificar_ponto_fraco, axis=1)
    
    return df_result

def identificar_ponto_forte(row):
    """Identifica o ponto mais forte do município"""
    scores = {
        'Barreiras Urbanas': row['score_barreiras'],
        'Mobilidade (UDAI)': row['score_udai'],
        'Transporte (TASM)': row['score_tasm']
    }
    return max(scores, key=scores.get)

def identificar_ponto_fraco(row):
    """Identifica o ponto mais fraco do município"""
    scores = {
        'Barreiras Urbanas': row['score_barreiras'],
        'Mobilidade (UDAI)': row['score_udai'],
        'Transporte (TASM)': row['score_tasm']
    }
    return min(scores, key=scores.get)

def gerar_recomendacoes(municipio_data):
    """
    Gera recomendações de políticas públicas baseadas nos dados do município
    
    Args:
        municipio_data (pd.Series): Dados do município
        
    Returns:
        dict: Dicionário com recomendações por área
    """
    recomendacoes = {
        'prioridade_alta': [],
        'prioridade_media': [],
        'prioridade_baixa': [],
        'pontos_fortes': []
    }
    
    # Analisar cada premissa
    # Barreiras Urbanas
    if municipio_data['score_barreiras'] < 30:
        recomendacoes['prioridade_alta'].append(
            "Infraestrutura de Acessibilidade: Investimento urgente em rampas, calçadas acessíveis e sinalização tátil"
        )
    elif municipio_data['score_barreiras'] < 60:
        recomendacoes['prioridade_media'].append(
            "Infraestrutura de Acessibilidade: Melhorar e expandir calçadas e rampas existentes"
        )
    else:
        recomendacoes['pontos_fortes'].append(
            "Infraestrutura de Acessibilidade: Boa condição das calçadas e rampas"
        )
    
    # Deslocamento UDAI
    if municipio_data['score_udai'] < 30:
        recomendacoes['prioridade_alta'].append(
            "Mobilidade Urbana: Expandir rede de transporte público e melhorar frequência de linhas"
        )
    elif municipio_data['score_udai'] < 60:
        recomendacoes['prioridade_media'].append(
            "Mobilidade Urbana: Otimizar rotas e horários do transporte público"
        )
    else:
        recomendacoes['pontos_fortes'].append(
            "Mobilidade Urbana: Boa disponibilidade de transporte público"
        )
    
    # Transporte TASM
    if municipio_data['score_tasm'] < 30:
        recomendacoes['prioridade_alta'].append(
            "Qualidade do Transporte: Modernizar frota, melhorar terminais e investir em infraestrutura"
        )
    elif municipio_data['score_tasm'] < 60:
        recomendacoes['prioridade_media'].append(
            "Qualidade do Transporte: Manter investimentos em melhorias contínuas"
        )
    else:
        recomendacoes['pontos_fortes'].append(
            "Qualidade do Transporte: Boa qualidade e investimentos em transporte"
        )
    
    # Recomendações baseadas no índice geral
    if municipio_data['indice_unificado'] < 40:
        recomendacoes['prioridade_alta'].insert(0,
            "🚨 ATENÇÃO URGENTE: Município em situação crítica de acessibilidade. Necessário plano emergencial"
        )
    
    return recomendacoes

def obter_estatisticas_cluster(df_final, cluster_id):
    """
    Obtém estatísticas descritivas de um cluster específico
    
    Args:
        df_final (pd.DataFrame): DataFrame completo
        cluster_id (int): ID do cluster
        
    Returns:
        dict: Estatísticas do cluster
    """
    df_cluster = df_final[df_final['cluster_ordenado'] == cluster_id]
    
    stats = {
        'quantidade': len(df_cluster),
        'percentual': (len(df_cluster) / len(df_final)) * 100,
        'indice_medio': df_cluster['indice_unificado'].mean(),
        'indice_min': df_cluster['indice_unificado'].min(),
        'indice_max': df_cluster['indice_unificado'].max(),
        'barreiras_medio': df_cluster['score_barreiras'].mean(),
        'udai_medio': df_cluster['score_udai'].mean(),
        'tasm_medio': df_cluster['score_tasm'].mean(),
        'municipios_top5': df_cluster.nlargest(5, 'indice_unificado')['municipio'].tolist()
    }
    
    return stats