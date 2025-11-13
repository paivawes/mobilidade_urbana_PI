# Dashboard 4 - Índice de Acessibilidade Unificado

## 📋 Sumário

- [Visão Geral](#visão-geral)
- [O que é o Índice Unificado?](#o-que-é-o-índice-unificado)
- [Machine Learning Aplicado](#machine-learning-aplicado)
- [Metodologia Completa](#metodologia-completa)
- [Como Usar o Dashboard](#como-usar-o-dashboard)
- [Principais Descobertas](#principais-descobertas)
- [Instalação e Execução](#instalação-e-execução)
- [Estrutura de Arquivos](#estrutura-de-arquivos)
- [Glossário Técnico](#glossário-técnico)

---

## 🎯 Visão Geral

O **Dashboard do Índice de Acessibilidade Unificado** é o produto final deste projeto, combinando as **3 premissas de acessibilidade** em um único índice através de técnicas avançadas de **Machine Learning**.

### Objetivo

Criar um **índice único e objetivo** que represente a acessibilidade geral de cada município de São Paulo, permitindo:
- Comparações diretas entre municípios
- Identificação de prioridades de investimento
- Categorização automática por nível de acessibilidade
- Recomendações de políticas públicas baseadas em dados

### As 3 Premissas Integradas

1. **Premissa 1 - Barreiras Urbanas** (35% do peso)
   - Infraestrutura física de acessibilidade
   - Calçadas, rampas, sinalização tátil
   - Score original: 0-100

2. **Premissa 2 - Mobilidade/UDAI** (35% do peso)
   - Acesso ao deslocamento urbano
   - Transporte público, ferrovia, ônibus
   - Score original: 0-10 → normalizado para 0-100

3. **Premissa 3 - Transporte/TASM** (30% do peso)
   - Qualidade do transporte público
   - Infraestrutura, serviços, investimentos, feedback
   - Score original: 0-1 → normalizado para 0-100

---

## 🤖 O que é o Índice Unificado?

O **Índice de Acessibilidade Unificado** é uma pontuação de **0 a 100** que sintetiza as três premissas em um único número, representando o nível geral de acessibilidade de um município.

### Características

- **Escala 0-100**: Facilita interpretação intuitiva
- **Ponderado**: Cada premissa tem peso específico baseado em sua importância
- **Baseado em ML**: Categorização automática por K-Means Clustering
- **Comparável**: Permite comparação direta entre municípios
- **Acionável**: Gera recomendações específicas de melhoria

### Categorias Automáticas

Através de K-Means Clustering, os municípios são classificados em **5 categorias**:

| Categoria | Descrição | Ações Necessárias |
|-----------|-----------|-------------------|
| 🟦 **Excelente** | Alta acessibilidade em todas as premissas | Manter e expandir boas práticas |
| 🟩 **Bom** | Boa acessibilidade com pequenas lacunas | Melhorias pontuais |
| 🟨 **Regular** | Acessibilidade moderada com gaps significativos | Investimentos direcionados |
| 🟧 **Insuficiente** | Baixa acessibilidade em várias áreas | Plano de ação prioritário |
| 🟥 **Crítico** | Acessibilidade muito precária | Intervenção urgente necessária |

---

## 🔬 Machine Learning Aplicado

Este dashboard utiliza **3 técnicas principais de Machine Learning**:

### 1️⃣ Normalização de Scores

**Problema:** As 3 premissas têm escalas diferentes:
- Barreiras: 0-100
- UDAI: 0-10
- TASM: 0-1

**Solução:** Normalização Min-Max para escala única 0-100

```python
Score Normalizado = (Score Original × 100) / Máximo da Escala

# Exemplos:
Barreiras: 75 → 75/100 × 100 = 75
UDAI: 6.5 → 6.5/10 × 100 = 65
TASM: 0.82 → 0.82/1 × 100 = 82
```

### 2️⃣ PCA (Principal Component Analysis)

**O que é:** Técnica de redução de dimensionalidade que transforma as 3 premissas em 2 componentes principais

**Objetivo:** 
- Capturar a maior variação possível nos dados
- Identificar padrões ocultos entre as premissas
- Visualizar municípios em 2D mantendo máxima informação

**Como funciona:**
1. Padroniza os 3 scores usando StandardScaler
2. Encontra as direções de maior variância
3. Projeta os dados nessas direções (componentes principais)

**Resultado:**
- Componente 1: Captura maior variância (tipicamente 60-70%)
- Componente 2: Captura segunda maior variância (tipicamente 20-30%)
- Total: ~90% da variância explicada

**Interpretação:**
- Municípios próximos no gráfico PCA têm perfis similares de acessibilidade
- Municípios afastados têm perfis muito diferentes
- Útil para identificar outliers e grupos naturais

### 3️⃣ K-Means Clustering

**O que é:** Algoritmo de agrupamento que divide municípios em 5 clusters (categorias)

**Objetivo:**
- Categorização automática e objetiva
- Identificar grupos de municípios com perfis similares
- Eliminar subjetividade na classificação

**Como funciona:**
1. Define 5 centroids iniciais (k-means++ para melhor inicialização)
2. Atribui cada município ao centroid mais próximo
3. Recalcula centroids baseado nos municípios de cada grupo
4. Repete até convergência (max 300 iterações)

**Features usadas:**
- Índice Unificado
- Componente PCA 1
- Componente PCA 2

**Métricas de Qualidade:**

| Métrica | O que mede |

Valor Ideal |
|---------|------------|-------------|
| **Silhouette Score** | Quão bem separados estão os clusters | Próximo de 1 |
| **Davies-Bouldin Index** | Compacidade e separação dos clusters | Próximo de 0 |
| **Inertia** | Soma das distâncias ao centroid | Quanto menor melhor |

**Pós-processamento:**
- Clusters são ordenados por índice médio (0=melhor, 4=pior)
- Mapeamento para categorias intuitivas (Excelente, Bom, etc.)

### 4️⃣ Índice Ponderado

**Fórmula:**

```
Índice Unificado = (Barreiras × 0.35) + 
                   (UDAI × 0.35) + 
                   (TASM × 0.30)
```

**Justificativa dos Pesos:**

- **Barreiras Urbanas (35%):** Infraestrutura física é fundamental para qualquer tipo de deslocamento
- **Mobilidade/UDAI (35%):** Acesso ao transporte público é igualmente crítico
- **Transporte/TASM (30%):** Qualidade complementa quantidade/disponibilidade

---

## 📊 Metodologia Completa

### Passo 1: Carregamento de Dados

```python
# Carregar as 3 premissas
df_barreiras = carregar_dados_barreiras()  # 645 municípios, escala 0-100
df_udai = carregar_dados_udai()            # 644 municípios, escala 0-10
df_tasm = carregar_dados_tasm()            # 644 municípios, escala 0-1
```

### Passo 2: Normalização

```python
# Normalizar para escala comum 0-100
df_unified['score_barreiras'] = df_barreiras['accessibility_score']
df_unified['score_udai'] = df_udai['udai_score'] * 10
df_unified['score_tasm'] = df_tasm['adjusted_score'] * 100
```

### Passo 3: Cálculo do Índice

```python
# Aplicar pesos
df_unified['indice_unificado'] = (
    df_unified['score_barreiras'] * 0.35 +
    df_unified['score_udai'] * 0.35 +
    df_unified['score_tasm'] * 0.30
)

# Garantir faixa 0-100
df_unified['indice_unificado'] = df_unified['indice_unificado'].clip(0, 100)
```

### Passo 4: PCA

```python
# Padronizar features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df[['score_barreiras', 'score_udai', 'score_tasm']])

# Aplicar PCA
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

# Adicionar ao DataFrame
df['pca_component_1'] = X_pca[:, 0]
df['pca_component_2'] = X_pca[:, 1]
```

### Passo 5: K-Means

```python
# Preparar features para clustering
X_cluster = df[['indice_unificado', 'pca_component_1', 'pca_component_2']]
X_cluster_scaled = scaler.fit_transform(X_cluster)

# Aplicar K-Means
kmeans = KMeans(n_clusters=5, init='k-means++', random_state=42)
clusters = kmeans.fit_predict(X_cluster_scaled)

# Ordenar clusters por índice médio
cluster_means = df.groupby('cluster')['indice_unificado'].mean().sort_values(ascending=False)
cluster_mapping = {old: new for new, old in enumerate(cluster_means.index)}
df['cluster_ordenado'] = df['cluster'].map(cluster_mapping)

# Mapear para categorias
df['categoria'] = df['cluster_ordenado'].map({
    0: 'Excelente', 1: 'Bom', 2: 'Regular', 
    3: 'Insuficiente', 4: 'Crítico'
})
```

### Passo 6: Enriquecimento de Dados

```python
# Adicionar informações extras
df['ranking'] = df['indice_unificado'].rank(ascending=False, method='min')
df['percentil'] = ((len(df) - df['ranking'] + 1) / len(df)) * 100
df['ponto_forte'] = identificar_ponto_forte(df)
df['ponto_fraco'] = identificar_ponto_fraco(df)
```

---

## 💡 Como Usar o Dashboard

### Aba 1: 📊 Visão Geral

**O que encontrar:**
- Índice médio estadual
- Melhor e pior município
- Histograma de distribuição
- Gráfico de categorias
- Tabela completa
- Estatísticas por categoria

**Como usar:**
1. Observe o índice médio para entender o nível geral
2. Analise a distribuição para ver concentrações
3. Verifique a tabela de estatísticas por categoria
4. Use a tabela completa para buscar municípios específicos

**Insights possíveis:**
- Qual a situação geral de acessibilidade no estado?
- Há concentração em alguma categoria?
- Quantos municípios estão críticos?

---

### Aba 2: 🔍 Por Município

**O que encontrar:**
- Busca de município
- Ficha completa com índice, ranking, percentil
- Scores das 3 premissas
- Pontos fortes e fracos
- Gráfico radar comparativo
- Análise de gaps
- Municípios similares

**Como usar:**
1. Selecione seu município
2. Veja o índice e ranking estadual
3. Compare scores das premissas com média estadual
4. Identifique qual premissa precisa de mais atenção
5. Veja municípios similares para benchmarking

**Insights possíveis:**
- Como está meu município comparado ao estado?
- Onde investir primeiro (maior gap)?
- Quais municípios têm perfil similar?

---

### Aba 3: 🏆 Rankings

**O que encontrar:**
- Top 20 melhores municípios
- Bottom 20 municípios críticos
- Gráficos de barras horizontais coloridos

**Como usar:**
1. Identifique os líderes em acessibilidade
2. Veja quais municípios precisam atenção urgente
3. Analise padrões entre os top e bottom
4. Use top como benchmarks

**Insights possíveis:**
- Quem são os exemplos a seguir?
- Quais municípios precisam intervenção imediata?
- Há padrões regionais/populacionais?

---

### Aba 4: 🤖 Machine Learning

**O que encontrar:**
- Métricas de qualidade do ML
- Gráfico PCA (scatter 2D)
- Análise dos 5 clusters
- Variância explicada

**Como usar:**
1. Verifique as métricas de qualidade do modelo
2. Explore o gráfico PCA para ver agrupamentos naturais
3. Identifique municípios outliers
4. Entenda a distribuição por cluster

**Insights possíveis:**
- O modelo está bem ajustado?
- Há grupos naturais de municípios?
- Algum município está muito diferente dos demais?

---

### Aba 5: 📈 Comparação Premissas

**O que encontrar:**
- Médias das 3 premissas
- Box plots comparativos
- Matriz de correlação
- Scatter matrix (múltiplas visões)
- Análise detalhada por premissa

**Como usar:**
1. Compare as médias para ver qual premissa está pior
2. Analise distribuições nos box plots
3. Verifique correlações entre premissas
4. Use scatter matrix para ver relações complexas

**Insights possíveis:**
- Qual premissa está mais deficiente no estado?
- As premissas são independentes ou correlacionadas?
- Melhorar uma premissa impacta outras?

---

### Aba 6: 💡 Recomendações

**O que encontrar:**
- Análise de prioridades do município
- Recomendações por nível de urgência
- Identificação de pontos fortes
- Sugestões práticas de ação

**Como usar:**
1. Selecione um município
2. Veja a análise de gaps (maior/menor lacuna)
3. Leia recomendações por prioridade
4. Use como base para plano de ação

**Níveis de Prioridade:**
- 🚨 **Alta:** Ações urgentes (score < 30)
- ⚠️ **Média:** Ações importantes (score 30-60)
- ✅ **Pontos Fortes:** Manter e expandir (score > 60)
- ℹ️ **Baixa:** Melhorias graduais

---

## 📈 Principais Descobertas

### Estatísticas Gerais

*(Serão atualizadas após primeira execução)*

- **Total de Municípios Analisados:** 644
- **Índice Médio Estadual:** ~XX.X
- **Range:** XX.X a XX.X
- **Desvio Padrão:** ~X.X

### Distribuição por Categoria

| Categoria | Quantidade | Percentual | Índice Médio |
|-----------|------------|------------|--------------|
| Excelente | X | X.X% | XX.X |
| Bom | X | X.X% | XX.X |
| Regular | X | X.X% | XX.X |
| Insuficiente | X | X.X% | XX.X |
| Crítico | X | X.X% | XX.X |

### Análise das Premissas

**Médias Estaduais:**
- Barreiras Urbanas: ~XX.X/100
- Mobilidade (UDAI): ~XX.X/100
- Transporte (TASM): ~XX.X/100

### Qualidade do Modelo ML

**PCA:**
- Variância Explicada Comp 1: ~XX%
- Variância Explicada Comp 2: ~XX%
- Total: ~XX% (ideal > 85%)

**K-Means:**
- Silhouette Score: ~X.XXX (ideal próximo de 1)
- Davies-Bouldin: ~X.XXX (ideal próximo de 0)
- Inertia: ~XXXX

---

## 🚀 Instalação e Execução

### Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes)
- Dados das 3 premissas no diretório `/PI/Premissas/`

### Passo 1: Navegar ao Diretório

```bash
cd /home/mateuslima/PI/Dashboards/dashboard_4_indice_unificado
```

### Passo 2: Instalar Dependências

```bash
pip install -r requirements.txt
```

**Bibliotecas principais:**
- `streamlit==1.28.0` - Framework do dashboard
- `pandas==2.0.3` - Manipulação de dados
- `plotly==5.17.0` - Visualizações interativas
- `numpy==1.24.3` - Operações numéricas
- `scikit-learn==1.3.0` - Machine Learning (PCA, K-Means)

### Passo 3: Executar

```bash
streamlit run app.py
```

### Passo 4: Acessar

O dashboard abrirá automaticamente em:
```
http://localhost:8501
```

### Troubleshooting

**Erro: Módulo não encontrado**
```bash
pip install --upgrade -r requirements.txt
```

**Erro: Dados não encontrados**
- Verificar estrutura de diretórios
- Caminhos esperados:
  - `/PI/Premissas/Barreirias Urbanas/`
  - `/PI/Premissas/Deslocamento/`
  - `/PI/Premissas/Transporte/TASM_Results/`

**Dashboard não carrega**
- Verificar porta 8501 disponível
- Tentar porta alternativa: `streamlit run app.py --server.port 8502`

---

## 📁 Estrutura de Arquivos

```
dashboard_4_indice_unificado/
├── app.py                          # Aplicação principal (438 linhas)
├── requirements.txt                # Dependências
├── README.md                       # Esta documentação
├── ml/                            # Módulo de Machine Learning
│   ├── __init__.py
│   └── ml_model.py                # Modelos ML (430 linhas)
│       ├── normalizar_scores()
│       ├── calcular_indice_unificado()
│       ├── aplicar_pca()
│       ├── aplicar_kmeans()
│       ├── pipeline_ml_completo()
│       ├── gerar_recomendacoes()
│       └── obter_estatisticas_cluster()
└── utils/                         # Utilitários
    ├── __init__.py
    ├── data_loader.py             # Carregamento de dados (328 linhas)
    │   ├── carregar_e_processar_dados_unificados()
    │   ├── filtrar_dados()
    │   ├── obter_municipio_por_nome()
    │   ├── obter_municipios_similares()
    │   ├── obter_estatisticas_por_categoria()
    │   ├── calcular_correlacoes()
    │   └── calcular_gap_analysis()
    └── visualizations.py          # Visualizações (379 linhas)
        ├── criar_grafico_distribuicao_indice()
        ├── criar_scatter_pca()
        ├── criar_radar_municipio()
        ├── criar_grafico_ranking()
        ├── criar_mapa_calor_premissas()
        ├── criar_boxplot_premissas()
        ├── criar_scatter_matriz_premissas()
        ├── criar_grafico_gap_analysis()
        └── criar_grafico_evolucao_cluster()
```

**Total:** ~1,575 linhas de código + documentação

---

## 📖 Glossário Técnico

### Machine Learning

**PCA (Principal Component Analysis)**
> Técnica de redução de dimensionalidade que transforma múltiplas variáveis correlacionadas em componentes independentes, preservando máxima variância.

**K-Means Clustering**
> Algoritmo de agrupamento não supervisionado que divide dados em k clusters baseado em similaridade (distância).

**Silhouette Score**
> Métrica que mede quão similar cada ponto é ao seu próprio cluster comparado a outros clusters. Varia de -1 a 1 (1 = perfeito).

**Davies-Bouldin Index**  
> Métrica que avalia a razão entre dispersão dentro do cluster e separação entre clusters. Quanto menor, melhor (0 = ideal).

**StandardScaler**
> Padroniza features removendo a média e escalando para variância unitária (z-score).

**MinMaxScaler**
> Normaliza features para um range específico, geralmente [0,1].

**Inertia**
> Soma das distâncias quadradas de cada ponto ao seu centroid. Menor valor indica clusters mais compactos.

### Estatísticas

**Percentil**
> Posição relativa em uma distribuição. Percentil 90 = melhor que 90% dos valores.

**Variância Explicada**
> Proporção da variância total dos dados capturada por cada componente principal.

**Correlação**
> Medida de relacionamento linear entre duas variáveis (-1 a 1).

**Desvio Padrão**
> Medida de dispersão dos dados em relação à média.

### Específicos do Projeto

**Índice Unificado**
> Pontuação 0-100 que combina as 3 premissas de acessibilidade com pesos definidos.

**Gap (Lacuna)**
> Diferença entre o score atual e o ideal (100). Indica quanto falta melhorar.

**Ponto Forte**
> Premissa com maior score relativo do município.

**Ponto Fraco**
> Premissa com menor score relativo, indicando prioridade de investimento.

**Cluster**
> Grupo de municípios com perfis similares de acessibilidade.

**Categoria**
> Classificação qualitativa (Excelente, Bom, Regular, Insuficiente, Crítico).

---

## 🔄 Atualizações e Manutenção

### Adicionando Novos Dados

Para atualizar o dashboard com dados mais recentes:

1. Substitua os arquivos CSV nas pastas de premissas
2. Mantenha os mesmos nomes de colunas
3. Execute novamente: `streamlit run app.py`
4. O cache do Streamlit será atualizado automaticamente

### Ajustando Pesos

Para modificar os pesos das premissas, edite em [`ml_model.py`](ml/ml_model.py:16):

```python
PESOS_PREMISSAS = {
    'barreiras_urbanas': 0.35,    # Ajuste aqui
    'deslocamento_udai': 0.35,     # Ajuste aqui
    'transporte_tasm': 0.30        # Ajuste aqui
}
# Certifique-se que a soma seja 1.0 (100%)
```

### Alterando Número de Clusters

Para mudar de 5 para outro número de categorias, edite em [`ml_model.py`](ml/ml_model.py:277):

```python
def aplicar_kmeans(df_with_pca, n_clusters=5):  # Altere o valor padrão
```

**Nota:** Ajuste também o mapeamento de categorias conforme necessário.

---

**Dashboards Desenvolvidos:**
1. Dashboard 1 - Barreiras Urbanas
2. Dashboard 2 - Mobilidade/UDAI
3. Dashboard 3 - Transporte/TASM
4. Dashboard 4 - Índice Unificado (este)

**Técnicas Aplicadas:**
- Normalização de dados
- Análise de Componentes Principais (PCA)
- K-Means Clustering
- Geração de recomendações baseadas em dados

---

**Desenvolvido com 🤖 Machine Learning e 💙 para melhorar a acessibilidade em São Paulo**

*Última atualização: Novembro 2025*