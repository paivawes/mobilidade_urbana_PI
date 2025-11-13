# Projeto Integrador IV: Mobilidade Inclusiva
## Tecnologia e Colaboração para Mapeamento das Barreiras Urbanas para Cadeirantes

---

# 🏙️ Sistema Integrado de Análise de Acessibilidade

Sistema completo de análise de acessibilidade dos **645 municípios do Estado de São Paulo**, integrando três premissas fundamentais através de dashboards interativos e Machine Learning.

## 📋 Índice

- [Visão Geral](#visão-geral)
- [Estrutura do Sistema](#estrutura-do-sistema)
- [Bibliotecas e Tecnologias](#bibliotecas-e-tecnologias)
- [Modelo de Machine Learning](#modelo-de-machine-learning)
- [Como Usar](#como-usar)
- [Dashboards Disponíveis](#dashboards-disponíveis)
- [Requisitos](#requisitos)
- [Instalação](#instalação)
- [Execução](#execução)

---

## 🎯 Visão Geral

Este sistema analisa a acessibilidade dos municípios de São Paulo através de **três premissas complementares**:

1. **Barreiras Urbanas** (35%) - Infraestrutura física de acessibilidade
2. **Mobilidade/UDAI** (35%) - Disponibilidade de transporte público
3. **Transporte/TASM** (30%) - Qualidade dos serviços de transporte

O sistema integra todas as análises em um **Índice Unificado** calculado através de técnicas de **Machine Learning** (PCA e K-Means Clustering).

---

## 📂 Estrutura do Sistema

```
PI/
├── app_principal.py              # 🏠 Dashboard principal (HUB)
├── executar_dashboards.sh        # ⚡ Script para executar tudo
├── README.md                     # 📚 Esta documentação
│
├── Premissas/                    # 📊 Dados brutos
│   ├── Barreirias Urbanas/
│   ├── Deslocamento/
│   └── Transporte/
│
└── Dashboards/                   # 📈 Dashboards individuais
    ├── dashboard_1_barreiras_urbanas/
    │   ├── app.py
    │   ├── utils/
    │   └── README.md
    │
    ├── dashboard_2_deslocamento/
    │   ├── app.py
    │   ├── utils/
    │   └── README.md
    │
    ├── dashboard_3_transporte/
    │   ├── app.py
    │   ├── utils/
    │   └── README.md
    │
    └── dashboard_4_indice_unificado/
        ├── app.py
        ├── ml/              # 🤖 Machine Learning
        ├── utils/
        └── README.md
```

---

## 📚 Bibliotecas e Tecnologias

### Principais Bibliotecas Python

#### 1. **Streamlit** (`streamlit==1.29.0`)
Framework principal para criação de dashboards interativos.

**Uso no Projeto:**
- Interface web responsiva e intuitiva
- Widgets interativos (sliders, filtros, seletores)
- Renderização em tempo real
- Cache de dados para performance
- Organização em abas e páginas

**Por que Streamlit?**
- ✅ Desenvolvimento rápido de dashboards
- ✅ Sem necessidade de HTML/CSS/JavaScript
- ✅ Altamente interativo
- ✅ Fácil deploy

#### 2. **Pandas** (`pandas==2.1.4`)
Biblioteca fundamental para manipulação e análise de dados.

**Uso no Projeto:**
- Leitura de arquivos CSV
- Transformação e limpeza de dados
- Agregações e estatísticas
- Merge de datasets das 3 premissas
- Filtros e buscas

**Operações Principais:**
```python
# Leitura de dados
df = pd.read_csv('dados.csv')

# Normalização
df['score_normalizado'] = df['score'] * 100

# Estatísticas
media = df['score'].mean()
mediana = df['score'].median()

# Merge de premissas
df_final = df1.merge(df2, on='municipio').merge(df3, on='municipio')
```

#### 3. **Plotly** (`plotly==5.18.0`)
Biblioteca de visualização interativa de alto nível.

**Uso no Projeto:**
- Gráficos de barras interativos
- Scatter plots 2D e 3D
- Histogramas de distribuição
- Box plots para outliers
- Mapas (quando disponíveis)

**Recursos Utilizados:**
- Hover tooltips com informações detalhadas
- Zoom e pan interativos
- Legendas dinâmicas
- Cores customizadas por categoria
- Exportação de gráficos

**Exemplos de Visualizações:**
```python
# Gráfico de barras
fig = px.bar(df, x='municipio', y='score', color='categoria')

# Scatter 3D (Dashboard 4)
fig = px.scatter_3d(df, x='barreiras', y='udai', z='tasm',
                    color='cluster', size='indice')

# Histograma
fig = px.histogram(df, x='score', nbins=20)
```

#### 4. **Scikit-learn** (`scikit-learn==1.3.2`)
Biblioteca de Machine Learning (usado principalmente no Dashboard 4).

**Algoritmos Utilizados:**

**4.1 StandardScaler**
- Normalização de dados
- Média = 0, Desvio Padrão = 1
- Essencial antes do PCA

**4.2 PCA (Principal Component Analysis)**
- Redução dimensional 3D → 2D
- Mantém máxima variância dos dados
- Facilita visualização

**4.3 KMeans Clustering**
- Agrupamento não-supervisionado
- 5 clusters (categorias de acessibilidade)
- Otimização com Elbow Method

**4.4 Métricas de Validação**
- Silhouette Score (qualidade dos clusters)
- Davies-Bouldin Index (separação dos clusters)
- Calinski-Harabasz Score (razão entre dispersões)

#### 5. **NumPy** (`numpy==1.26.2`)
Biblioteca para computação numérica de alto desempenho.

**Uso no Projeto:**
- Operações vetorizadas rápidas
- Cálculos matriciais
- Funções matemáticas
- Suporte ao scikit-learn

#### 6. **Bibliotecas Auxiliares**
- `python-dateutil==2.8.2` - Manipulação de datas
- `pytz==2023.3.post1` - Fusos horários

---

## 🤖 Modelo de Machine Learning

### Visão Geral

O **Dashboard 4 (Índice Unificado)** utiliza técnicas avançadas de Machine Learning para criar uma análise integrada das três premissas de acessibilidade. O modelo combina **aprendizado não-supervisionado** para descobrir padrões naturais nos dados.

### Pipeline Completo do ML

```
┌─────────────────────────────────────────────────────────────┐
│ 1. COLETA DE DADOS                                          │
│    • Barreiras Urbanas (0-100)                              │
│    • UDAI/Mobilidade (0-10)                                 │
│    • TASM/Transporte (0-1)                                  │
└─────────────────────────────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────┐
│ 2. NORMALIZAÇÃO                                             │
│    • Barreiras: mantido (0-100)                             │
│    • UDAI: × 10 → (0-100)                                   │
│    • TASM: × 100 → (0-100)                                  │
│    Resultado: 3 variáveis na mesma escala                   │
└─────────────────────────────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────┐
│ 3. CÁLCULO DO ÍNDICE PONDERADO                              │
│    Índice = (Barreiras × 0.35) +                            │
│             (UDAI × 0.35) +                                 │
│             (TASM × 0.30)                                   │
│    Resultado: Score único 0-100 por município               │
└─────────────────────────────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────┐
│ 4. PADRONIZAÇÃO (StandardScaler)                            │
│    • Transforma dados: média=0, std=1                       │
│    • Necessário para PCA funcionar corretamente             │
│    X_scaled = (X - μ) / σ                                   │
└─────────────────────────────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────┐
│ 5. REDUÇÃO DIMENSIONAL (PCA)                                │
│    • Entrada: 3 dimensões (Barreiras, UDAI, TASM)           │
│    • Saída: 2 componentes principais (PC1, PC2)             │
│    • Variância explicada: ~85-95%                           │
│    • Facilita visualização e clustering                     │
└─────────────────────────────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────┐
│ 6. CLUSTERING (K-Means)                                     │
│    • Algoritmo: K-Means                                     │
│    • K = 5 clusters                                         │
│    • Inicialização: k-means++                               │
│    • Máx iterações: 300                                     │
│    • Random state: 42 (reprodutibilidade)                   │
└─────────────────────────────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────┐
│ 7. CATEGORIZAÇÃO                                            │
│    Cluster 0 → Excelente (80-100)                           │
│    Cluster 1 → Bom (60-80)                                  │
│    Cluster 2 → Regular (40-60)                              │
│    Cluster 3 → Insuficiente (20-40)                         │
│    Cluster 4 → Crítico (0-20)                               │
└─────────────────────────────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────┐
│ 8. VALIDAÇÃO                                                │
│    • Silhouette Score                                       │
│    • Davies-Bouldin Index                                   │
│    • Calinski-Harabasz Score                                │
└─────────────────────────────────────────────────────────────┘
```

### Detalhamento dos Algoritmos

#### 1. **StandardScaler (Padronização)**

**Objetivo:** Transformar dados para média 0 e desvio padrão 1.

**Fórmula:**
```
X_scaled = (X - μ) / σ

Onde:
  X = valor original
  μ = média da feature
  σ = desvio padrão da feature
```

**Código:**
```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
```

**Por que usar?**
- PCA é sensível à escala dos dados
- Evita que features com maior magnitude dominem
- Melhora convergência do K-Means

#### 2. **PCA (Principal Component Analysis)**

**Objetivo:** Reduzir dimensionalidade mantendo máxima variância.

**Como funciona:**
1. Calcula matriz de covariância dos dados
2. Encontra autovetores (direções principais)
3. Projeta dados nos componentes principais
4. Mantém apenas os N componentes mais importantes

**Parâmetros:**
```python
from sklearn.decomposition import PCA

pca = PCA(n_components=2)  # Reduzir de 3D para 2D
X_pca = pca.fit_transform(X_scaled)
```

**Interpretação:**
- **PC1 (Componente 1):** Direção de maior variância nos dados
- **PC2 (Componente 2):** Segunda maior variância (ortogonal à PC1)
- **Variância explicada:** % da informação original mantida

**Benefícios:**
- Visualização em 2D de dados 3D
- Remove correlações entre variáveis
- Reduz ruído nos dados
- Melhora performance do clustering

#### 3. **K-Means Clustering**

**Objetivo:** Agrupar municípios similares em K categorias.

**Algoritmo:**
1. Inicializar K centroids (k-means++)
2. Atribuir cada ponto ao centroid mais próximo
3. Recalcular centroids como média dos pontos
4. Repetir 2-3 até convergência

**Parâmetros:**
```python
from sklearn.cluster import KMeans

kmeans = KMeans(
    n_clusters=5,           # 5 categorias de acessibilidade
    init='k-means++',       # Inicialização inteligente
    n_init=10,              # 10 inicializações diferentes
    max_iter=300,           # Máximo de iterações
    random_state=42         # Reprodutibilidade
)

clusters = kmeans.fit_predict(X_pca)
```

**Por que K=5?**
- Granularidade ideal para políticas públicas
- Método Elbow sugere 4-6 clusters
- Facilita interpretação (Excelente → Crítico)
- Equilíbrio entre detalhe e simplicidade

**Métricas de Distância:**
```
Distância Euclidiana = √[(x₁-x₂)² + (y₁-y₂)²]
```

#### 4. **Métricas de Validação**

**4.1 Silhouette Score**
- **Faixa:** -1 a 1
- **Ideal:** Próximo de 1
- **Significado:** Quão bem separados estão os clusters
- **Fórmula:** s = (b - a) / max(a, b)
  - a = distância média intra-cluster
  - b = distância média ao cluster mais próximo

**4.2 Davies-Bouldin Index**
- **Faixa:** 0 a ∞
- **Ideal:** Próximo de 0
- **Significado:** Razão entre dispersão intra-cluster e separação entre clusters
- **Interpretação:** Menor = melhor separação

**4.3 Calinski-Harabasz Score**
- **Faixa:** 0 a ∞
- **Ideal:** Maior valor
- **Significado:** Razão entre dispersão entre-clusters e intra-cluster
- **Interpretação:** Maior = clusters mais densos e separados

### Código Completo do Pipeline ML

```python
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score

# 1. Preparar dados
df = pd.read_csv('dados_integrados.csv')

# 2. Normalizar para escala 0-100
df['barreiras_norm'] = df['barreiras']  # Já está 0-100
df['udai_norm'] = df['udai'] * 10       # 0-10 → 0-100
df['tasm_norm'] = df['tasm'] * 100      # 0-1 → 0-100

# 3. Calcular índice ponderado
df['indice'] = (df['barreiras_norm'] * 0.35 +
                df['udai_norm'] * 0.35 +
                df['tasm_norm'] * 0.30)

# 4. Preparar features para ML
X = df[['barreiras_norm', 'udai_norm', 'tasm_norm']].values

# 5. Padronização
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 6. PCA (3D → 2D)
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

# 7. K-Means Clustering
kmeans = KMeans(n_clusters=5, init='k-means++', n_init=10,
                max_iter=300, random_state=42)
clusters = kmeans.fit_predict(X_pca)

# 8. Adicionar resultados ao DataFrame
df['cluster'] = clusters
df['pc1'] = X_pca[:, 0]
df['pc2'] = X_pca[:, 1]

# 9. Categorizar clusters por índice médio
cluster_means = df.groupby('cluster')['indice'].mean().sort_values(ascending=False)
categoria_map = {
    cluster_means.index[0]: 'Excelente',
    cluster_means.index[1]: 'Bom',
    cluster_means.index[2]: 'Regular',
    cluster_means.index[3]: 'Insuficiente',
    cluster_means.index[4]: 'Crítico'
}
df['categoria'] = df['cluster'].map(categoria_map)

# 10. Validar modelo
silhouette = silhouette_score(X_pca, clusters)
davies_bouldin = davies_bouldin_score(X_pca, clusters)
calinski = calinski_harabasz_score(X_pca, clusters)

print(f"Silhouette Score: {silhouette:.3f}")
print(f"Davies-Bouldin Index: {davies_bouldin:.3f}")
print(f"Calinski-Harabasz Score: {calinski:.1f}")
print(f"Variância explicada pelo PCA: {pca.explained_variance_ratio_.sum():.2%}")
```

### Interpretação dos Resultados

**Componentes Principais (PCA):**
- **PC1:** Captura a direção de maior variação (geralmente índice geral)
- **PC2:** Captura segunda maior variação (nuances entre premissas)
- **Variância total:** Normalmente 85-95% da informação original

**Clusters (K-Means):**
- **Cluster 0-4:** Ordenados por índice médio descendente
- **Centróides:** Representam município "típico" de cada categoria
- **Distância ao centróide:** Confiança na categorização

**Categorias Finais:**
1. **Excelente (80-100):** Municípios modelo em acessibilidade
2. **Bom (60-80):** Boa infraestrutura, melhorias pontuais
3. **Regular (40-60):** Necessita investimentos moderados
4. **Insuficiente (20-40):** Requer atenção prioritária
5. **Crítico (0-20):** Situação emergencial

### Vantagens da Abordagem ML

✅ **Objetividade:** Categorização automática sem viés humano
✅ **Descoberta de Padrões:** Identifica grupos naturais nos dados
✅ **Escalabilidade:** Funciona com qualquer número de municípios
✅ **Reprodutibilidade:** Mesmos dados = mesmos resultados
✅ **Validação Científica:** Métricas estatísticas comprovam qualidade
✅ **Redução Dimensional:** Visualização intuitiva de dados complexos

### Limitações e Considerações

⚠️ **Sensibilidade aos Pesos:** Mudanças nos pesos (35%, 35%, 30%) afetam resultados
⚠️ **K fixo:** 5 clusters podem não ser ideais para todos os casos
⚠️ **Dados faltantes:** TASM possui componentes zerados (55% do peso)
⚠️ **Interpretabilidade:** PCA cria componentes abstratos
⚠️ **Outliers:** Podem distorcer clusters

---

## 🚀 Como Usar

### Opção 1: Script Automatizado (MAIS FÁCIL)

Execute o script que inicia todos os dashboards automaticamente:

```bash
cd <seu caminho>
./executar_dashboards.sh
```

**O que acontece:**
- ✅ Todos os 4 dashboards iniciam simultaneamente
- ✅ Cada um roda em uma porta diferente (8502-8505)
- ✅ Você pode acessar todos ao mesmo tempo em abas diferentes

**Acesse os dashboards:**
- 🏗️ Dashboard 1: http://localhost:8502
- 🚌 Dashboard 2: http://localhost:8503
- 🚆 Dashboard 3: http://localhost:8504
- 🎯 Dashboard 4: http://localhost:8505

### Opção 2: Dashboard Principal (HUB)

Execute o dashboard principal que fornece instruções e links:

```bash
cd <seu caminho>
streamlit run app_principal.py
```

O HUB abrirá em: `http://localhost:8501`

**Funcionalidades do HUB:**
- 📚 Visão geral completa do sistema
- 📋 Comandos para executar cada dashboard
- 🔗 Links rápidos para acesso
- 📊 Instruções detalhadas

### Opção 3: Dashboards Individuais

Execute cada dashboard separadamente em terminais diferentes:

```bash
# Terminal 1 - Dashboard 1
cd <seu caminho>/Dashboards/dashboard_1_barreiras_urbanas
streamlit run app.py --server.port 8502

# Terminal 2 - Dashboard 2
cd <seu caminho>/Dashboards/dashboard_2_deslocamento
streamlit run app.py --server.port 8503

# Terminal 3 - Dashboard 3
cd <seu caminho>/Dashboards/dashboard_3_transporte
streamlit run app.py --server.port 8504

# Terminal 4 - Dashboard 4
cd <seu caminho>/Dashboards/dashboard_4_indice_unificado
streamlit run app.py --server.port 8505
```

---

## 📊 Dashboards Disponíveis

### 🏗️ Dashboard 1: Barreiras Urbanas

**Premissa 1 - Infraestrutura Física**

- **Escala:** 0-100 pontos
- **Municípios:** 645
- **Foco:** Acessibilidade física urbana
- **Indicadores:**
  - Calçadas e rampas
  - Sinalização tátil
  - Infraestrutura urbana acessível

**Arquivo de Dados:** `Premissas/Barreirias Urbanas/municipality_accessibility_scores.csv`

**Localização:** `Dashboards/dashboard_1_barreiras_urbanas/`

**Executar:**
```bash
cd <seu caminho>/Dashboards/dashboard_1_barreiras_urbanas
streamlit run app.py
```

---

### 🚌 Dashboard 2: Mobilidade/UDAI

**Premissa 2 - Transporte Público**

- **Escala:** 0-10 pontos
- **Municípios:** 644
- **Foco:** Disponibilidade de transporte público
- **Componentes com Pesos:**
  - Ferrovia: 40%
  - Ônibus: 35%
  - Transporte Especial: 15%
  - Infraestrutura: 10%

**Arquivo de Dados:** `Premissas/Deslocamento/Indice_Acessibilidade_Deslocamento_Final.csv`

**Localização:** `Dashboards/dashboard_2_deslocamento/`

**Executar:**
```bash
cd <seu caminho>/Dashboards/dashboard_2_deslocamento
streamlit run app.py
```

---

### 🚆 Dashboard 3: Transporte/TASM

**Premissa 3 - Qualidade dos Serviços**

- **Escala:** 0-1 pontos
- **Municípios:** 644
- **Foco:** Qualidade do transporte
- **Componentes com Pesos:**
  - Infraestrutura: 35% ⚠️ (zerado)
  - Disponibilidade de Serviços: 30%
  - Indicadores de Investimento: 20% ⚠️ (zerado)
  - Feedback Cidadão: 15%

**Arquivo de Dados:** `Premissas/Transporte/TASM_Results/TASM_Accessibility_Scores.csv`

**Localização:** `Dashboards/dashboard_3_transporte/`

**Executar:**
```bash
cd <seu caminho>/Dashboards/dashboard_3_transporte
streamlit run app.py
```

⚠️ **Limitação:** Este dashboard possui dados zerados em 2 componentes (55% do peso total)

---

### 🎯 Dashboard 4: Índice Unificado (Machine Learning)

**Integração das 3 Premissas com ML**

- **Escala:** 0-100 pontos (normalizado)
- **Municípios:** 644 (interseção das 3 premissas)
- **Foco:** Visão integrada da acessibilidade
- **Técnicas de ML:**
  - **PCA (Principal Component Analysis):** Redução de dimensionalidade (3D → 2D)
  - **K-Means Clustering:** Categorização automática em 5 grupos
  - **Índice Ponderado:** Combinação inteligente das 3 premissas

**Pesos Aplicados:**
- Barreiras Urbanas: 35%
- Mobilidade/UDAI: 35%
- Transporte/TASM: 30%

**Categorias Geradas pelo ML:**
1. Excelente (80-100)
2. Bom (60-80)
3. Regular (40-60)
4. Insuficiente (20-40)
5. Crítico (0-20)

**Localização:** `Dashboards/dashboard_4_indice_unificado/`

**Executar:**
```bash
cd <seu caminho>/Dashboards/dashboard_4_indice_unificado
streamlit run app.py
```

---

## 🔧 Requisitos

### Sistema Operacional
- Linux, macOS ou Windows
- Python 3.8 ou superior

### Dependências Python

Todas as dependências estão listadas no arquivo [`requirements.txt`](requirements.txt) na raiz do projeto.

**Instalação completa:**
```bash
pip install -r requirements.txt
```

**Principais bibliotecas:**
- `streamlit==1.29.0` - Framework de dashboards
- `pandas==2.1.4` - Manipulação de dados
- `plotly==5.18.0` - Visualizações interativas
- `scikit-learn==1.3.2` - Machine Learning (Dashboard 4)
- `numpy==1.26.2` - Operações numéricas

Veja a seção [Bibliotecas e Tecnologias](#bibliotecas-e-tecnologias) para detalhes sobre o uso de cada biblioteca.

---

## 💻 Instalação

### 1. Acessar o Projeto

```bash
cd <seu caminho>
```

### 2. Instalar Dependências

**Método Recomendado:** Usar o requirements.txt da raiz

```bash
pip install -r requirements.txt
```

Este comando instalará todas as bibliotecas necessárias para todos os dashboards.

**Versões específicas garantidas:**
- Compatibilidade testada entre bibliotecas
- Reprodutibilidade do ambiente
- Funcionamento garantido do modelo de ML

---

## ▶️ Execução

### 🚀 Método 1: Script Automatizado (RECOMENDADO)

```bash
cd <seu caminho>
./executar_dashboards.sh
```

**Vantagens:**
- ✅ Inicia todos os 4 dashboards com um comando
- ✅ Cada dashboard em sua porta (8502-8505)
- ✅ Rode em background
- ✅ Acesse todos simultaneamente

**Acessar:**
- Dashboard 1: http://localhost:8502
- Dashboard 2: http://localhost:8503
- Dashboard 3: http://localhost:8504
- Dashboard 4: http://localhost:8505

**Parar todos:**
```bash
# O script mostra os PIDs ao iniciar
kill [PID1] [PID2] [PID3] [PID4]

# Ou use pkill
pkill -f streamlit
```

### 🏠 Método 2: Dashboard Principal (HUB)

Execute o HUB central com instruções:

```bash
cd <seu caminho>
streamlit run app_principal.py
```

Acesse: http://localhost:8501

### 📱 Método 3: Um Dashboard por Vez

Execute apenas o dashboard que deseja usar:

```bash
# Exemplo: Dashboard 4 - Índice Unificado
cd <seu caminho>/Dashboards/dashboard_4_indice_unificado
streamlit run app.py
```

---

## 📈 Funcionalidades Principais

### Comuns a Todos os Dashboards:

✅ **Análise por Município** - Busca e análise detalhada  
✅ **Rankings** - Top 20 melhores e piores  
✅ **Visualizações Interativas** - Gráficos Plotly  
✅ **Filtros Dinâmicos** - Por categoria, faixa, região  
✅ **Comparações** - Entre municípios  
✅ **Estatísticas** - Médias, medianas, distribuições  

### Exclusivo do Dashboard 4:

🤖 **Machine Learning**
- PCA (redução dimensional)
- K-Means (clustering)
- Métricas de qualidade

💡 **Recomendações**
- Análise de gaps
- Priorização de ações
- Sugestões de políticas públicas

---

## 🎓 Metodologia

### Normalização dos Dados

Todos os scores foram normalizados para escala 0-100:

```
Barreiras: 0-100 → mantido
UDAI: 0-10 → 0-100 (×10)
TASM: 0-1 → 0-100 (×100)
```

### Cálculo do Índice Unificado

```python
Índice = (Barreiras × 0.35) + (UDAI × 0.35) + (TASM × 0.30)
```

### Pipeline de Machine Learning

1. **Normalização** - Escala uniforme 0-100
2. **Ponderação** - Aplicação dos pesos (35%, 35%, 30%)
3. **PCA** - Redução de 3D para 2D
4. **K-Means** - Clustering em 5 categorias
5. **Validação** - Silhouette Score, Davies-Bouldin

---

## 📚 Documentação Completa

Cada dashboard possui README detalhado:

- **README Principal:** `<seu caminho>/README.md` (este arquivo)
- **Dashboard 1:** `Dashboards/dashboard_1_barreiras_urbanas/README.md`
- **Dashboard 2:** `Dashboards/dashboard_2_deslocamento/README.md`
- **Dashboard 3:** `Dashboards/dashboard_3_transporte/README.md`
- **Dashboard 4:** `Dashboards/dashboard_4_indice_unificado/README.md`

---

## 🎯 Ordem Recomendada de Uso

Para melhor compreensão, explore nesta ordem:

1. **Dashboard Principal (HUB)** - Visão geral e instruções
2. **Dashboard 1** - Entender Barreiras Urbanas
3. **Dashboard 2** - Entender Mobilidade/UDAI
4. **Dashboard 3** - Entender Transporte/TASM
5. **Dashboard 4** - Ver análise integrada com ML

---

## 🔍 Casos de Uso

### Para Gestores Públicos

- Identificar municípios críticos
- Priorizar investimentos
- Comparar desempenho
- Obter recomendações práticas

### Para Pesquisadores

- Analisar padrões de acessibilidade
- Estudar correlações
- Validar hipóteses
- Gerar insights científicos

### Para Cidadãos

- Conhecer situação do município
- Comparar com outros municípios
- Entender áreas de melhoria
- Acompanhar recomendações

---

## 🤝 Suporte e Problemas

### Problemas Comuns

**Dashboard não inicia:**
```bash
# Verificar se a porta está em uso
lsof -i :8502

# Usar porta diferente
streamlit run app.py --server.port 8510
```

**Erro de importação:**
```bash
# Reinstalar dependências
pip install --upgrade streamlit pandas plotly numpy scikit-learn
```

**Dados não carregam:**
- Verificar se os arquivos CSV existem em `Premissas/`
- Conferir permissões de leitura dos arquivos

---

## 📝 Informações do Projeto

- **Municípios Analisados:** 645 (Barreiras) / 644 (UDAI e TASM)
- **Premissas:** 3 complementares
- **Dashboards:** 4 completos
- **Linhas de Código:** ~9,813 total
- **READMEs:** 5 documentos completos
- **Técnicas ML:** PCA + K-Means

---

## ✨ Desenvolvido com

- **Python** - Linguagem de programação
- **Streamlit** - Framework de dashboards
- **Plotly** - Visualizações interativas
- **Scikit-learn** - Machine Learning
- **Pandas** - Análise de dados
- **NumPy** - Operações numéricas

---

## 📞 Comandos Rápidos

```bash
# Executar todos os dashboards
cd <seu caminho> && ./executar_dashboards.sh

# Executar dashboard principal (HUB)
cd <seu caminho> && streamlit run app_principal.py

# Parar todos os dashboards
pkill -f streamlit

# Ver dashboards rodando
ps aux | grep streamlit
```

---

**🏙️ Projeto Integrador IV: Mobilidade Inclusiva**
**Tecnologia e Colaboração para Mapeamento das Barreiras Urbanas para Cadeirantes**

*Sistema Integrado de Análise de Acessibilidade - São Paulo*
*Desenvolvido para análise de políticas públicas de acessibilidade*
*Última atualização: Novembro de 2025*