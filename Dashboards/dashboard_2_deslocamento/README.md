# 🚌 Dashboard 2 - Mobilidade e Deslocamento nas Cidades

## Índice de Acessibilidade ao Deslocamento Urbano (UDAI)
### Estado de São Paulo - 644 Municípios

---

## 📋 Índice

1. [Visão Geral](#visão-geral)
2. [O que é o UDAI?](#o-que-é-o-udai)
3. [Metodologia de Cálculo](#metodologia-de-cálculo)
4. [Categorias de Acessibilidade](#categorias-de-acessibilidade)
5. [Como Usar o Dashboard](#como-usar-o-dashboard)
6. [Principais Descobertas](#principais-descobertas)
7. [Fontes de Dados](#fontes-de-dados)
8. [Instalação e Execução](#instalação-e-execução)
9. [Estrutura do Projeto](#estrutura-do-projeto)
10. [Glossário](#glossário)

---

## 🎯 Visão Geral

Este dashboard apresenta uma análise interativa e visual da **acessibilidade ao deslocamento** nos 644 municípios do Estado de São Paulo, utilizando o **Índice de Acessibilidade ao Deslocamento Urbano (UDAI)**.

O UDAI avalia a qualidade e disponibilidade de diferentes modalidades de transporte público, considerando quatro componentes principais: transporte ferroviário, transporte rodoviário, transporte especial para pessoas com deficiência e infraestrutura geral.

### 🎯 Objetivos

- Fornecer uma visão clara da acessibilidade ao transporte público em São Paulo
- Identificar municípios com boa e má acessibilidade ao deslocamento
- Comparar diferentes regiões e tipos de municípios
- Apoiar decisões de políticas públicas em mobilidade urbana
- Facilitar o entendimento da distribuição dos serviços de transporte

---

## 🚌 O que é o UDAI?

O **UDAI (Índice de Acessibilidade ao Deslocamento Urbano)** é uma métrica que avalia a facilidade de deslocamento em um município através do transporte público.

### Por que é importante?

A mobilidade urbana é fundamental para:
- **Acesso a empregos**: Poder ir e voltar do trabalho
- **Inclusão social**: Garantir que todos possam se deslocar
- **Qualidade de vida**: Reduzir tempo de deslocamento
- **Desenvolvimento econômico**: Facilitar o comércio e serviços
- **Acessibilidade**: Garantir transporte para pessoas com deficiência

### Como funciona?

O UDAI combina informações de diferentes tipos de transporte e infraestrutura, gerando uma **pontuação de 0 a 10**, onde:
- **0** = Acessibilidade extremamente limitada
- **10** = Acessibilidade excelente

---

## 🧮 Metodologia de Cálculo

O UDAI é calculado combinando **4 componentes principais**, cada um com um peso diferente:

### 1. 🚆 Acessibilidade Ferroviária (Peso: 40%)

Avalia a presença e qualidade de:
- **Trens**: Linhas da CPTM
- **Metrô**: Linhas do Metrô de São Paulo
- **Densidade de estações**: Quantas estações por área
- **Qualidade das estações**: Acessibilidade e serviços

**Como é medido:**
- Municípios COM ferrovia: pontuação baseada em quantidade e qualidade de estações
- Municípios SEM ferrovia: pontuação baseada em proximidade a outros municípios com ferrovia

### 2. 🚌 Acessibilidade Rodoviária (Peso: 35%)

Avalia o transporte por ônibus:
- **Status metropolitano**: Municípios metropolitanos têm mais linhas
- **Integração com ferrovia**: Pontos de integração entre ônibus e trem/metrô
- **Fator geográfico**: Ajuste para municípios costeiros
- **Densidade de linhas**: Quantidade de linhas de ônibus disponíveis

**Como é medido:**
- Municípios metropolitanos recebem pontuação base mais alta
- Presença de ferrovia adiciona bônus
- Municípios costeiros têm ajuste específico

### 3. ♿ Transporte Especial (Peso: 15%)

Avalia serviços para pessoas com deficiência:
- **Veículos adaptados**: Ônibus com acessibilidade
- **Estações adaptadas**: Elevadores, rampas, pisos táteis
- **Serviços especiais**: Transporte porta-a-porta para PcD
- **Infraestrutura inclusiva**: Facilidades para mobilidade reduzida

**Como é medido:**
- Pontuação base por status metropolitano
- Bônus por estações totalmente acessíveis
- Ajuste por densidade populacional

### 4. 🏗️ Infraestrutura (Peso: 10%)

Avalia a qualidade geral da infraestrutura:
- **Qualidade das vias**: Estado de conservação
- **Terminais**: Quantidade e qualidade de terminais
- **Pontos de parada**: Abrigos e condições
- **Características urbanas**: Calçadas, iluminação, segurança

**Como é medido:**
- Pontuação base por características do município
- Bônus para infraestrutura ferroviária
- Bônus para municípios costeiros (infraestrutura portuária)

### Fórmula Final

```
UDAI = (Ferrovia × 40%) + (Ônibus × 35%) + 
       (Transporte Especial × 15%) + (Infraestrutura × 10%) ×
       Ajuste Demográfico × Fator Geográfico
```

### Sistema de Tratamento de Dados Ausentes

Para municípios sem dados diretos disponíveis, o sistema utiliza um **fallback hierárquico**:

1. **Nível 1**: Dados diretos do município
2. **Nível 2**: Média dos municípios metropolitanos
3. **Nível 3**: Média estadual
4. **Nível 4**: Pontuação mínima (0,5)
5. **Nível 5**: Zero (casos extremos)

---

## 🎯 Categorias de Acessibilidade

Os municípios são classificados em **5 categorias** baseadas na pontuação UDAI:

| Categoria | Faixa UDAI | Cor | Descrição | % Municípios |
|-----------|------------|-----|-----------|--------------|
| **Muito Baixa** 🔴 | 0,0 - 2,0 | Vermelho | Acessibilidade extremamente limitada, com poucos ou nenhum serviço de transporte público adequado | 87,1% |
| **Baixa** 🟠 | 2,1 - 4,0 | Laranja | Acessibilidade insuficiente, serviços de transporte existem mas são limitados | 0,0% |
| **Média** 🟡 | 4,1 - 6,0 | Amarelo | Acessibilidade moderada, serviços básicos disponíveis mas podem ser melhorados | 0,8% |
| **Alta** 🟢 | 6,1 - 8,0 | Verde | Boa acessibilidade, com serviços variados e qualidade satisfatória | 9,9% |
| **Muito Alta** 🔵 | 8,1 - 10,0 | Azul | Excelente acessibilidade, com infraestrutura completa e serviços de alta qualidade | 2,2% |

### O que significa cada categoria?

#### 🔴 Muito Baixa (0-2,0)
- Transporte público muito limitado ou inexistente
- Dependência de veículos particulares
- Dificuldade de acesso a serviços básicos
- **Recomendação**: Investimento urgente em infraestrutura básica de transporte

#### 🟠 Baixa (2,1-4,0)
- Serviços de transporte escassos
- Poucas opções de deslocamento
- Horários limitados
- **Recomendação**: Expandir linhas de ônibus e melhorar frequência

#### 🟡 Média (4,1-6,0)
- Transporte público básico disponível
- Algumas opções de deslocamento
- Pode haver limitações em horários ou rotas
- **Recomendação**: Melhorar qualidade e expandir cobertura

#### 🟢 Alta (6,1-8,0)
- Bom sistema de transporte público
- Várias opções de deslocamento
- Integração entre modalidades
- **Recomendação**: Manter qualidade e expandir para áreas não atendidas

#### 🔵 Muito Alta (8,1-10,0)
- Sistema integrado e completo
- Múltiplas modalidades disponíveis
- Alta frequência e qualidade
- **Recomendação**: Manter excelência e servir de modelo

---

## 📱 Como Usar o Dashboard

O dashboard possui **5 abas interativas**, cada uma com análises específicas:

### Aba 1: 📍 Visão Geral

**O que você encontra:**
- **Métricas principais**: Média UDAI, total de municípios, municípios com ferrovia e metropolitanos
- **Histograma**: Distribuição das pontuações UDAI
- **Gráfico de barras**: Quantidade de municípios por categoria
- **Tabela detalhada**: Estatísticas por categoria (quantidade, percentual, médias)

**Como usar:**
1. Observe as métricas no topo para entender o panorama geral
2. Analise o histograma para ver como os municípios se distribuem
3. Use a tabela para comparar categorias
4. Aplique filtros na sidebar para ver grupos específicos

### Aba 2: 🔍 Análise por Município

**O que você encontra:**
- **Busca de município**: Campo para encontrar qualquer município
- **Ficha completa**: Pontuação, ranking, categoria e características
- **Gráfico de barras**: Comparação dos 4 componentes com a média estadual
- **Gráfico radar**: Visualização dos componentes em radar
- **Municípios similares**: Top 10 com pontuação próxima

**Como usar:**
1. Digite o nome do município que deseja analisar
2. Veja a ficha completa com todas as informações
3. Analise os gráficos para entender os pontos fortes e fracos
4. Compare com municípios similares

**Exemplo prático:**
- Se você digitar "São Paulo", verá que possui UDAI 10,0 (Muito Alta)
- O gráfico de barras mostrará que São Paulo pontua bem em todos os 4 componentes
- Municípios similares incluem Osasco, Guarulhos e outros da região metropolitana

### Aba 3: 🏆 Rankings

**O que você encontra:**
- **Top 20 melhores**: Municípios com maior UDAI
- **Bottom 20 críticos**: Municípios com menor UDAI
- **Rankings por componente**: Top 5 em Ferrovia, Ônibus, Transporte Especial e Infraestrutura

**Como usar:**
1. Veja quais municípios são referência em acessibilidade
2. Identifique municípios que precisam de atenção urgente
3. Analise os rankings por componente para entender especializações

### Aba 4: 🗺️ Análise Regional

**O que você encontra:**
- **Metropolitanos vs Interior**: Comparação entre os dois grupos
- **Com vs Sem Ferrovia**: Impacto da presença de ferrovia
- **Costeiros vs Interior**: Diferenças entre regiões

**Como usar:**
1. Use os box plots para ver a distribuição em cada grupo
2. Compare as estatísticas nas tabelas
3. Identifique padrões regionais

**Principais insights:**
- Municípios metropolitanos têm UDAI médio muito superior
- Presença de ferrovia aumenta significativamente a pontuação
- Municípios costeiros têm desafios específicos

### Aba 5: 📊 Análise de Componentes

**O que você encontra:**
- **Seletor de componente**: Escolha qual componente analisar em detalhe
- **Distribuição**: Histograma do componente selecionado
- **Top 10**: Melhores municípios no componente
- **Correlações**: Gráficos de dispersão entre componentes
- **Estatísticas**: Tabela resumida de todos os componentes

**Como usar:**
1. Selecione o componente que deseja analisar
2. Veja a distribuição e identifique outliers
3. Analise as correlações para entender relações
4. Use as estatísticas para comparações numéricas

---

## 🔍 Principais Descobertas

### Dados Gerais

- **Total de municípios analisados**: 644
- **Pontuação média UDAI**: 2,44/10
- **Pontuação mediana**: 1,70/10
- **Desvio padrão**: 2,18

### Distribuição por Categoria

| Categoria | Quantidade | Percentual |
|-----------|------------|------------|
| Muito Baixa | 561 | 87,1% |
| Baixa | 0 | 0,0% |
| Média | 5 | 0,8% |
| Alta | 64 | 9,9% |
| Muito Alta | 14 | 2,2% |

### Características Especiais

- **Municípios com transporte ferroviário**: 16 (2,5%)
- **Municípios metropolitanos**: 81 (12,6%)
- **Municípios costeiros**: 17 (2,6%)

### Top 10 Municípios

1. **São Paulo** - UDAI: 10,00 (Muito Alta)
2. **Osasco** - UDAI: 10,00 (Muito Alta)
3. **Guarulhos** - UDAI: 10,00 (Muito Alta)
4. **Barueri** - UDAI: 10,00 (Muito Alta)
5. **Carapicuíba** - UDAI: 10,00 (Muito Alta)
6. **Franco da Rocha** - UDAI: 10,00 (Muito Alta)
7. **Itaquaquecetuba** - UDAI: 10,00 (Muito Alta)
8. **Mogi das Cruzes** - UDAI: 10,00 (Muito Alta)
9. **Itapevi** - UDAI: 10,00 (Muito Alta)
10. **Jundiaí** - UDAI: 9,90 (Muito Alta)

### Insights Principais

1. **Concentração Metropolitana**: 87% dos municípios têm acessibilidade muito baixa, enquanto os 14 municípios de topo são todos metropolitanos

2. **Impacto da Ferrovia**: Municípios com transporte ferroviário têm UDAI médio de 9,5, enquanto os sem ferrovia têm média de 1,7

3. **Desigualdade Regional**: Há uma grande diferença entre municípios metropolitanos (média 7,2) e interior (média 1,7)

4. **Municípios Costeiros**: Apresentam desafios específicos devido à geografia, com UDAI médio de 1,53

5. **Componente Dominante**: O componente de Ferrovia (40% do peso) é o que mais diferencia municípios de alto UDAI dos demais

---

## 📁 Fontes de Dados

### Arquivo Principal

**Nome**: `Indice_Acessibilidade_Deslocamento_Final.csv`

**Localização**: `/home/mateuslima/PI/Premissas/Deslocamento/`

**Conteúdo**: Dados de acessibilidade para 644 municípios

### Colunas Principais

| Coluna | Descrição | Tipo |
|--------|-----------|------|
| `municipality_id` | ID único do município | Inteiro |
| `municipality` | Nome do município | Texto |
| `udai_score` | Pontuação UDAI (0-10) | Decimal |
| `udai_rank` | Ranking estadual | Inteiro |
| `udai_percentile` | Percentil | Decimal |
| `accessibility_category` | Categoria (Very Low, Low, etc.) | Texto |
| `rail_score` | Pontuação ferrovia | Decimal |
| `bus_score` | Pontuação ônibus | Decimal |
| `special_transport_score` | Pontuação transporte especial | Decimal |
| `infrastructure_score` | Pontuação infraestrutura | Decimal |
| `confidence_score` | Confiança dos dados | Decimal |
| `has_rail_transport` | Possui ferrovia (0/1) | Booleano |
| `is_metropolitan` | É metropolitano (0/1) | Booleano |
| `is_coastal` | É costeiro (0/1) | Booleano |

### Fontes Originais

- **CPTM** (Companhia Paulista de Trens Metropolitanos): Dados de estações e linhas de trem
- **Metrô de São Paulo**: Informações sobre linhas de metrô
- **SPTrans**: Dados de ônibus metropolitanos
- **Secretaria de Transportes do Estado de São Paulo**: Infraestrutura geral
- **IBGE**: Dados populacionais e geográficos

---

## 🚀 Instalação e Execução

### Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Passo a Passo

1. **Instalar dependências**:
```bash
cd /home/mateuslima/PI/Dashboards/dashboard_2_deslocamento
pip install -r requirements.txt
```

2. **Executar o dashboard**:
```bash
streamlit run app.py
```

3. **Acessar no navegador**:
   - O dashboard abrirá automaticamente
   - URL padrão: `http://localhost:8501`

### Dependências

```
streamlit==1.28.0
pandas==2.0.3
plotly==5.17.0
numpy==1.24.3
```

---

## 📂 Estrutura do Projeto

```
dashboard_2_deslocamento/
│
├── app.py                          # Aplicação principal do dashboard
├── requirements.txt                # Dependências Python
├── README.md                       # Este arquivo
│
└── utils/                          # Módulos auxiliares
    ├── __init__.py                # Inicializador do pacote
    ├── data_loader.py             # Funções de carregamento de dados
    └── visualizations.py          # Funções de visualização (Plotly)
```

### Descrição dos Arquivos

#### `app.py` (698 linhas)
Arquivo principal contendo:
- Configuração do Streamlit
- Estrutura das 5 abas
- Lógica de filtros
- Integração com módulos utils

#### `utils/data_loader.py` (210 linhas)
Funções de manipulação de dados:
- `carregar_dados()`: Carrega CSV do UDAI
- `processar_dados()`: Processa e enriquece dados
- `obter_estatisticas_gerais()`: Calcula estatísticas
- `filtrar_dados()`: Aplica filtros
- `buscar_municipio()`: Busca município específico
- `obter_municipios_similares()`: Encontra municípios similares

#### `utils/visualizations.py` (466 linhas)
Funções de visualização com Plotly:
- `criar_mapa_udai()`: Mapa geográfico
- `criar_histograma_udai()`: Histograma distribuição
- `criar_grafico_componentes_barras()`: Barras dos componentes
- `criar_radar_comparativo()`: Gráfico radar
- `criar_grafico_ranking()`: Rankings top/bottom
- `criar_boxplot_comparacao()`: Box plots comparativos
- `criar_scatter_componentes()`: Scatter plots
- `criar_distribuicao_componente()`: Distribuições
- `criar_mapa_calor_categorias()`: Distribuição por categoria

---

## 📚 Glossário

### Termos Técnicos

**UDAI (Índice de Acessibilidade ao Deslocamento Urbano)**
- Métrica que avalia a facilidade de deslocamento em um município através do transporte público
- Escala de 0 a 10
- Combina 4 componentes com pesos diferentes

**Município Metropolitano**
- Município que faz parte de uma região metropolitana
- Geralmente possui maior densidade populacional
- Melhor infraestrutura de transporte

**Transporte Especial**
- Serviços de transporte adaptados para pessoas com deficiência
- Inclui veículos adaptados e infraestrutura acessível

**Confidence Score**
- Indicador de confiança nos dados utilizados
- Varia de 0 a 1
- Quanto maior, mais confiáveis são os dados

**Fallback Hierárquico**
- Sistema de substituição de dados ausentes
- Usa médias de grupos similares quando dados diretos não estão disponíveis

### Siglas

- **CPTM**: Companhia Paulista de Trens Metropolitanos
- **PcD**: Pessoa com Deficiência
- **IBGE**: Instituto Brasileiro de Geografia e Estatística

---

## ⚠️ Limitações Conhecidas

1. **Dados de Ferrovia**: Disponíveis apenas para 16 municípios (2,5%)
2. **Municípios Costeiros**: Pontuações podem estar subestimadas devido a características específicas
3. **Dados de Ônibus**: Informações limitadas para municípios não-metropolitanos
4. **Atualização**: Dados refletem situação de até novembro de 2025
