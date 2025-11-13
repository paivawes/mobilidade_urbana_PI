# Dashboard 3 - Qualidade do Transporte Público (TASM)

## 📋 Sumário

- [Visão Geral](#visão-geral)
- [O que é TASM?](#o-que-é-tasm)
- [Metodologia de Cálculo](#metodologia-de-cálculo)
- [Os 4 Componentes TASM](#os-4-componentes-tasm)
- [Categorias de Acessibilidade](#categorias-de-acessibilidade)
- [Como Usar o Dashboard](#como-usar-o-dashboard)
- [Principais Descobertas](#principais-descobertas)
- [Fontes de Dados](#fontes-de-dados)
- [Instalação e Execução](#instalação-e-execução)
- [Limitações Importantes](#limitações-importantes)
- [Glossário](#glossário)

---

## 🎯 Visão Geral

O **Dashboard de Qualidade do Transporte Público (TASM)** é uma ferramenta interativa desenvolvida em Streamlit para análise da acessibilidade ao transporte público nos 645 municípios do Estado de São Paulo.

**TASM** significa **Transportation Accessibility Scoring Methodology** (Metodologia de Pontuação de Acessibilidade ao Transporte).

### Objetivo

Este dashboard permite visualizar e comparar a qualidade do transporte público entre os municípios de São Paulo, identificando:
- Municípios com melhor e pior desempenho
- Pontos fortes e fracos em cada componente
- Tendências e padrões de acessibilidade
- Áreas que necessitam de investimentos prioritários

---

## 🚌 O que é TASM?

TASM é um índice que mede a **qualidade e acessibilidade do transporte público** municipal em uma escala de **0 a 1**, onde:

- **0** = Acessibilidade crítica (muito ruim)
- **1** = Acessibilidade excelente (muito boa)

O TASM considera **4 aspectos fundamentais** do transporte público:

1. **Infraestrutura** (35% do peso)
   - Qualidade das estações, terminais e pontos de parada
   - Cobertura da rede de transporte

2. **Disponibilidade de Serviços** (30% do peso)
   - Quantidade e variedade de linhas disponíveis
   - Frequência e horários de operação

3. **Indicadores de Investimento** (20% do peso)
   - Investimentos em melhorias e expansão
   - Modernização da frota e sistemas

4. **Feedback dos Cidadãos** (15% do peso)
   - Satisfação dos usuários
   - Reclamações e elogios registrados

### Por que TASM é importante?

Um bom sistema de transporte público:
- ✅ Facilita o acesso ao trabalho, educação e saúde
- ✅ Reduz o trânsito e a poluição
- ✅ Promove inclusão social e mobilidade urbana
- ✅ Melhora a qualidade de vida dos cidadãos

---

## 🧮 Metodologia de Cálculo

### Fórmula TASM

```
Score TASM = (Infraestrutura × 35%) + 
             (Disponibilidade de Serviços × 30%) + 
             (Indicadores de Investimento × 20%) + 
             (Feedback dos Cidadãos × 15%) × 
             Ajuste Geográfico × 
             Ajuste Demográfico
```

### Processo de Cálculo

1. **Coleta de Dados**
   - Dados de infraestrutura de transporte (metrô, trem, ônibus)
   - Registros de serviços disponíveis
   - Informações sobre investimentos públicos
   - Feedback cidadão via sistema 156

2. **Normalização**
   - Todos os componentes são normalizados para escala 0-1
   - Usa-se normalização Min-Max para padronizar valores

3. **Ponderação**
   - Cada componente recebe seu peso específico
   - Soma ponderada resulta no score base

4. **Ajustes Contextuais**
   - **Ajuste Geográfico**: Considera localização (região metropolitana, litoral, etc.)
   - **Ajuste Demográfico**: Pondera pelo tamanho da população

5. **Score Final**
   - Score ajustado entre 0 e 1
   - Categorização automática em 5 níveis

### Tratamento de Dados Faltantes

Para municípios sem dados completos, usa-se **imputação hierárquica**:

1. Se disponível: dados diretos do município
2. Se não: média dos municípios da mesma região
3. Se não: média dos municípios de porte similar
4. Se não: média estadual
5. Último caso: valor mínimo (0)

**Nível de Confiança**: Cada município possui um indicador de confiança (0-100%) que reflete a qualidade dos dados disponíveis.

---

## 📊 Os 4 Componentes TASM

### 1️⃣ Infraestrutura (35% do peso total)

**O que mede:**
- Número e qualidade de estações de metrô/trem
- Terminais de ônibus e pontos de parada
- Acessibilidade física (rampas, elevadores)
- Cobertura geográfica da rede

**Como interpretar:**
- **Alto (>0.7)**: Infraestrutura moderna e abrangente
- **Médio (0.4-0.7)**: Infraestrutura básica presente
- **Baixo (<0.4)**: Infraestrutura deficiente ou ausente

**⚠️ Status Atual**: **Dados não disponíveis** (todos os municípios com score 0)

---

### 2️⃣ Disponibilidade de Serviços (30% do peso total)

**O que mede:**
- Percentual de frota acessível (ônibus adaptados)
- Número de linhas de transporte
- Horários e frequência de operação
- Diversidade de modais (metrô, trem, ônibus)

**Como interpretar:**
- **Alto (>0.7)**: Serviços abundantes e variados
- **Médio (0.4-0.7)**: Serviços básicos disponíveis
- **Baixo (<0.4)**: Poucos serviços ou indisponíveis

**✅ Status Atual**: **Dados disponíveis** para 100% dos municípios

**Estatísticas:**
- Média estadual: **0.154** (baixa)
- Variação: 0.000 a 0.300
- Maioria dos municípios abaixo de 0.200

---

### 3️⃣ Indicadores de Investimento (20% do peso total)

**O que mede:**
- Investimentos em obras de transporte
- Expansão da rede
- Modernização da frota
- Novos projetos e inaugurações

**Como interpretar:**
- **Alto (>0.7)**: Investimentos constantes e significativos
- **Médio (0.4-0.7)**: Investimentos moderados
- **Baixo (<0.4)**: Poucos ou nenhum investimento

**⚠️ Status Atual**: **Dados não disponíveis** (todos os municípios com score 0)

---

### 4️⃣ Feedback dos Cidadãos (15% do peso total)

**O que mede:**
- Solicitações de acessibilidade via sistema 156
- Reclamações sobre transporte
- Elogios e sugestões
- Índice de satisfação dos usuários

**Como interpretar:**
- **Alto (>0.7)**: Boa avaliação dos usuários
- **Médio (0.4-0.7)**: Avaliação regular
- **Baixo (<0.4)**: Insatisfação generalizada

**✅ Status Atual**: **Dados disponíveis** para 100% dos municípios

**Estatísticas:**
- Média estadual: **0.963** (alta)
- Variação: 0.927 a 0.998
- Maioria dos municípios acima de 0.950

**Nota:** Scores altos podem indicar **poucos usuários** registrando feedback, não necessariamente satisfação elevada.

---

## 🏆 Categorias de Acessibilidade

O score TASM classifica os municípios em **5 categorias**:

### 🟦 Excelente (0.8 - 1.0)
- Transporte público de alta qualidade
- Infraestrutura moderna e completa
- Serviços abundantes e frequentes
- Alta satisfação dos usuários

**Municípios nesta categoria:** 0

---

### 🟩 Bom (0.6 - 0.8)
- Bom sistema de transporte público
- Infraestrutura adequada
- Serviços satisfatórios
- Boa avaliação dos usuários

**Municípios nesta categoria:** 0

---

### 🟨 Regular (0.4 - 0.6)
- Sistema de transporte funcional mas com lacunas
- Infraestrutura básica
- Serviços limitados
- Avaliação moderada

**Municípios nesta categoria:** 0

---

### 🟧 Insuficiente (0.2 - 0.4)
- Sistema de transporte precário
- Infraestrutura deficiente
- Poucos serviços disponíveis
- Baixa satisfação

**Municípios nesta categoria:** 58 (9.0%)

**Exemplos:**
- Dourado (0.236)
- Novais (0.236)
- Miguelópolis (0.233)
- Campinas (0.232)
- Franco da Rocha (0.233)

---

### 🟥 Crítico (0.0 - 0.2)
- Sistema de transporte muito precário ou inexistente
- Infraestrutura inadequada
- Serviços escassos
- Graves problemas de acessibilidade

**Municípios nesta categoria:** 586 (91.0%)

**Exemplos de municípios críticos:**
- Monte Azul Paulista (0.099) - Pior score
- São Bernardo do Campo (0.142)
- Mogi Mirim (0.144)
- Monte Castelo (0.145)
- Catanduva (0.146)

---

## 💡 Como Usar o Dashboard

### Aba 1: 📊 Visão Geral

**O que você encontra:**
- Score TASM médio do estado
- Total de municípios analisados
- Melhor e pior município
- Distribuição dos scores
- Municípios por categoria
- Tabela completa com dados detalhados

**Como usar:**
1. Observe as métricas principais no topo
2. Analise o histograma para entender a distribuição
3. Veja quantos municípios há em cada categoria
4. Use a tabela para buscar municípios específicos
5. Consulte as estatísticas resumidas

**Insights que você pode obter:**
- Qual o nível geral de acessibilidade no estado?
- A maioria dos municípios está em qual categoria?
- Há grande variação entre municípios?

---

### Aba 2: 🔍 Análise por Município

**O que você encontra:**
- Busca de município específico
- Ficha completa do município
- Score TASM, ranking e percentil
- Análise dos 4 componentes
- Comparação com média estadual
- Municípios similares

**Como usar:**
1. Selecione um município no dropdown
2. Veja todas as informações na ficha
3. Compare os componentes com a média estadual
4. Analise quais componentes estão acima/abaixo da média
5. Descubra municípios com scores similares

**Insights que você pode obter:**
- Como está meu município comparado aos outros?
- Quais componentes precisam de melhoria?
- Quais municípios têm perfil similar?

---

### Aba 3: 🏆 Rankings

**O que você encontra:**
- Top 20 melhores municípios
- Bottom 20 municípios críticos
- Rankings por componente individual
- Gráficos e tabelas interativas

**Como usar:**
1. Veja os municípios com melhor desempenho
2. Identifique os que precisam de atenção urgente
3. Compare rankings de diferentes componentes
4. Analise padrões entre os top e bottom

**Insights que você pode obter:**
- Quem são os líderes em transporte público?
- Quais municípios precisam de investimento urgente?
- Há municípios bons em alguns componentes mas ruins em outros?

---

### Aba 4: 📈 Análise de Componentes

**O que você encontra:**
- Análise detalhada de cada componente
- Distribuição dos scores por componente
- Top 10 municípios por componente
- Correlação entre componentes
- Estatísticas descritivas

**Como usar:**
1. Selecione um componente para análise
2. Veja a distribuição no histograma
3. Identifique os municípios destaque
4. Analise correlações entre componentes
5. Consulte estatísticas resumidas

**Insights que você pode obter:**
- Algum componente está particularmente deficiente?
- Componentes estão correlacionados ou independentes?
- Onde o estado como um todo precisa melhorar?

---

### Aba 5: ⚠️ Qualidade dos Dados

**O que você encontra:**
- Nível de confiança dos dados
- Comparação score original vs ajustado
- Status dos componentes (disponíveis/zerados)
- Recomendações de uso dos dados
- Limitações conhecidas

**Como usar:**
1. Verifique o nível de confiança médio
2. Entenda quais componentes têm dados
3. Veja o impacto dos ajustes nos scores
4. Leia as recomendações antes de usar dados
5. Considere limitações ao fazer análises

**Insights que você pode obter:**
- Quão confiáveis são os dados?
- Quais componentes estão faltando?
- Como usar os dados de forma responsável?

---

## 🎯 Principais Descobertas

### Estatísticas Gerais

- **Total de Municípios:** 644
- **Score TASM Médio:** 0.133 (crítico)
- **Variação:** 0.099 a 0.166
- **Desvio Padrão:** 0.018 (baixa variação)

### Distribuição por Categoria

| Categoria | Quantidade | Percentual |
|-----------|------------|------------|
| Excelente | 0 | 0.0% |
| Bom | 0 | 0.0% |
| Regular | 0 | 0.0% |
| Insuficiente | 58 | 9.0% |
| **Crítico** | **586** | **91.0%** |

**Observação Importante:** A grande maioria (91%) dos municípios está na categoria "Crítico", o que indica graves problemas de acessibilidade ao transporte público no estado.

### Top 10 Melhores Municípios

1. **Dourado** - Score: 0.166
2. **Novais** - Score: 0.236
3. **Dobrada** - Score: 0.235
4. **Tejupá** - Score: 0.236
5. **Embu das Artes** - Score: 0.235
6. **Cândido Rodrigues** - Score: 0.234
7. **Ribeirão Pires** - Score: 0.234
8. **Miguelópolis** - Score: 0.233
9. **Chavantes** - Score: 0.233
10. **Campinas** - Score: 0.232

**Nota:** Mesmo os "melhores" municípios têm scores baixos (< 0.25), indicando problemas gerais de transporte público.

### Top 10 Municípios Críticos

1. **Monte Azul Paulista** - Score: 0.099 (pior)
2. **São Bernardo do Campo** - Score: 0.142
3. **Mogi Mirim** - Score: 0.144
4. **Monte Castelo** - Score: 0.145
5. **São Luiz do Paraitinga** - Score: 0.145
6. **Parapuã** - Score: 0.146
7. **Rancharia** - Score: 0.146
8. **Catanduva** - Score: 0.146
9. **Campo Limpo Paulista** - Score: 0.146
10. **Vinhedo** - Score: 0.146

### Componentes - Status e Médias

| Componente | Peso | Dados Disponíveis | Média | Status |
|------------|------|-------------------|-------|--------|
| Infraestrutura | 35% | ❌ Não (0%) | 0.000 | Zerado |
| Disponibilidade de Serviços | 30% | ✅ Sim (100%) | 0.154 | Disponível |
| Indicadores de Investimento | 20% | ❌ Não (0%) | 0.000 | Zerado |
| Feedback dos Cidadãos | 15% | ✅ Sim (100%) | 0.963 | Disponível |

**Impacto:** Apenas 45% do peso total do TASM possui dados (Serviços 30% + Feedback 15%), o que limita significativamente a precisão do índice.

### Nível de Confiança

- **Confiança Média:** 40%
- **Todos os municípios:** 40% de confiança
- **Interpretação:** Baixa confiança devido a dados majoritariamente imputados

---

## 📂 Fontes de Dados

### Estrutura do Arquivo Principal

**Arquivo:** `TASM_Accessibility_Scores.csv`

**Colunas:**

| Coluna | Tipo | Descrição |
|--------|------|-----------|
| `Municipio` | string | Nome do município |
| `adjusted_score` | float | Score TASM ajustado (0-1) |
| `original_score` | float | Score TASM original antes de ajustes |
| `confidence_level` | float | Nível de confiança dos dados (0-1) |
| `geographic_adjustment` | float | Fator de ajuste geográfico |
| `demographic_adjustment` | float | Fator de ajuste demográfico |
| `accessibility_level` | string | Categoria (Crítico, Insuficiente, etc.) |
| `infrastructure_score` | float | Score do componente Infraestrutura |
| `service_availability_score` | float | Score do componente Disponibilidade de Serviços |
| `investment_indicators_score` | float | Score do componente Indicadores de Investimento |
| `citizen_feedback_score` | float | Score do componente Feedback dos Cidadãos |

### Arquivos Complementares

1. **TASM_Detailed_Scores.csv** - Scores desagregados por componente
2. **TASM_Confidence_Levels.csv** - Níveis de confiança detalhados
3. **TASM_Data_Quality.csv** - Indicadores de qualidade dos dados
4. **TASM_Methodology_Documentation.md** - Documentação técnica da metodologia
5. **TASM_Summary_Statistics.json** - Estatísticas resumidas em JSON

### Fontes de Dados Primários

Segundo a metodologia TASM, os dados foram coletados de:

1. **Sistema de Metrô de São Paulo**
   - Informações sobre estações e inaugurações
   - Dados de infraestrutura ferroviária

2. **SPTrans - São Paulo Transporte S.A.**
   - Percentual de frota acessível
   - Dados de linhas e frequências

3. **Sistema Atende**
   - Dados de transporte especializado
   - Número de passageiros atendidos

4. **Obras Públicas Municipais**
   - Investimentos em infraestrutura de transporte
   - Projetos de expansão e melhoria

5. **Sistema 156 (Ouvidoria)**
   - Solicitações relacionadas à acessibilidade
   - Reclamações e elogios sobre transporte

**Observação:** A disponibilidade e qualidade dos dados varia significativamente entre municípios, com concentração em São Paulo capital.

---

## 🚀 Instalação e Execução

### Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Passo 1: Clonar ou Baixar o Projeto

```bash
cd /home/mateuslima/PI/Dashboards/dashboard_3_transporte
```

### Passo 2: Instalar Dependências

```bash
pip install -r requirements.txt
```

**Bibliotecas instaladas:**
- `streamlit==1.28.0` - Framework do dashboard
- `pandas==2.0.3` - Manipulação de dados
- `plotly==5.17.0` - Visualizações interativas
- `numpy==1.24.3` - Operações numéricas

### Passo 3: Executar o Dashboard

```bash
streamlit run app.py
```

### Passo 4: Acessar no Navegador

O dashboard abrirá automaticamente em:
```
http://localhost:8501
```

### Estrutura de Arquivos

```
dashboard_3_transporte/
├── app.py                          # Aplicação principal
├── requirements.txt                # Dependências
├── README.md                       # Esta documentação
└── utils/
    ├── __init__.py                 # Inicializador do pacote
    ├── data_loader.py              # Carregamento e processamento de dados
    └── visualizations.py           # Funções de visualização
```

### Solução de Problemas

**Erro: Módulo não encontrado**
```bash
pip install --upgrade -r requirements.txt
```

**Erro: Arquivo de dados não encontrado**
- Verifique se a estrutura de diretórios está correta
- Caminho esperado: `/PI/Premissas/Transporte/TASM_Results/`

**Dashboard não carrega**
- Verifique se a porta 8501 está disponível
- Tente: `streamlit run app.py --server.port 8502`

---

## ⚠️ Limitações Importantes

### 1. Componentes com Dados Zerados

**Problema:** 2 dos 4 componentes TASM estão completamente zerados:
- ❌ Infraestrutura (35% do peso) = 0 para todos os municípios
- ❌ Indicadores de Investimento (20% do peso) = 0 para todos os municípios

**Impacto:**
- 55% do peso total do índice não tem dados
- O score TASM reflete apenas "Disponibilidade de Serviços" (30%) e "Feedback dos Cidadãos" (15%)
- Comparações entre municípios são parciais

**Recomendação:**
- Interpretar scores como **indicativos** e não medidas precisas
- Focar análises em "Disponibilidade de Serviços" (componente mais confiável)
- Aguardar atualização dos dados de Infraestrutura e Investimento

### 2. Baixo Nível de Confiança

**Problema:** Todos os municípios apresentam confiança de apenas 40%

**Causa:**
- Dados majoritariamente **imputados** (estimados) ao invés de coletados
- Concentração de dados primários em São Paulo capital
- Falta de informações detalhadas para municípios menores

**Impacto:**
- Scores podem não refletir a realidade com precisão
- Maior margem de erro nas estimativas
- Necessidade de validação com outras fontes

**Recomendação:**
- Usar dados para comparações **relativas** entre municípios
- Não tratar scores como valores absolutos
- Complementar com informações locais quando possível

### 3. Distribuição Concentrada

**Problema:** 91% dos municípios estão em apenas uma categoria (Crítico)

**Causa:**
- Genuína deficiência de transporte público na maioria dos municípios
- Componentes zerados puxam todos os scores para baixo
- Metodologia pode não capturar adequadamente as variações

**Impacto:**
- Pouca diferenciação entre a maioria dos municípios
- Dificuldade em identificar níveis intermediários de qualidade
- Rankings podem não ser muito informativos

**Recomendação:**
- Analisar diferenças dentro da categoria Crítico
- Focar em componentes individuais para insights mais detalhados
- Considerar análises qualitativas complementares

### 4. Feedback dos Cidadãos pode ser Enganoso

**Problema:** Scores de Feedback muito altos (média 0.963)

**Causa Possível:**
- Municípios com pouco uso de transporte público têm poucos registros de reclamação
- Alto score pode indicar **ausência de usuários** e não satisfação
- Metodologia inverte a lógica esperada

**Impacto:**
- Componente pode distorcer interpretação
- Municípios críticos podem parecer "bem avaliados"
- Não reflete necessariamente qualidade do serviço

**Recomendação:**
- Interpretar Feedback com cautela
- Cruzar com dados de "Disponibilidade de Serviços"
- Considerar contexto populacional do município

### 5. Ausência de Categorias Superiores

**Problema:** Nenhum município nas categorias Excelente, Bom ou Regular

**Causa:**
- Componentes zerados impedem scores altos
- Genuína deficiência de transporte público estadual
- Metodologia pode ser muito rigorosa

**Impacto:**
- Impossibilidade de identificar "modelos" de excelência
- Todo o estado precisa de melhorias
- Falta de benchmarks positivos

**Recomendação:**
- Focar em identificar "melhores" dentro do Crítico/Insuficiente
- Usar como diagnóstico para planejamento de políticas
- Aguardar atualização de dados para melhor diferenciação

### 6. Dados Desatualizados ou Incompletos

**Problema:** Metodologia indica limitações temporais

**Data de Geração:** 2025-11-06
**Fontes:** Dados históricos de períodos variados

**Impacto:**
- Scores podem não refletir situação atual
- Mudanças recentes não capturadas
- Tendências podem estar desatualizadas

**Recomendação:**
- Verificar data de atualização dos dados
- Confirmar situação atual com fontes locais
- Solicitar atua lizações periódicas

---

## 🔖 Glossário

### Termos Técnicos

**Acessibilidade ao Transporte**
> Facilidade com que pessoas podem usar o transporte público, considerando disponibilidade, qualidade e adequação do serviço.

**Ajuste Demográfico**
> Fator de correção que considera o tamanho da população do município no cálculo do score.

**Ajuste Geográfico**
> Fator de correção que considera características geográficas (região metropolitana, litoral, interior) no cálculo do score.

**Componente**
> Cada uma das 4 dimensões avaliadas pelo TASM (Infraestrutura, Serviços, Investimento, Feedback).

**Confidence Level (Nível de Confiança)**
> Indicador percentual (0-100%) que mede a qualidade e disponibilidade dos dados para cada município.

**Feedback dos Cidadãos**
> Componente que mede a satisfação dos usuários através de registros no sistema de ouvidoria (156).

**Imputação de Dados**
> Técnica estatística para estimar valores ausentes baseando-se em dados de municípios similares ou médias regionais.

**Indicadores de Investimento**
> Componente que mede investimentos públicos em infraestrutura e melhorias de transporte.

**Infraestrutura de Transporte**
> Componente que mede a qualidade física das instalações (estações, terminais, pontos de parada, etc.).

**Normalização Min-Max**
> Técnica que transforma todos os valores para a escala 0-1, onde 0 é o mínimo e 1 é o máximo observado.

**Percentil**
> Posição relativa de um município em relação aos demais (percentil 90 = melhor que 90% dos municípios).

**Ponderação**
> Atribuição de pesos diferentes aos componentes de acordo com sua importância relativa.

**Ranking**
> Posição ordinal do município quando todos são ordenados do melhor (1º) ao pior (644º) score.

**Score Ajustado**
> Score TASM final após aplicação de todos os ajustes geográficos e demográficos.

**Score Original**
> Score TASM antes da aplicação de ajustes contextuais.

**Serviço de Transporte Especializado**
> Transporte adaptado para pessoas com deficiência ou mobilidade reduzida (ex: Sistema Atende).

**Sistema 156**
> Central de atendimento da prefeitura onde cidadãos registram solicitações, reclamações e elogios.

**TASM**
> Transportation Accessibility Scoring Methodology - Metodologia de Pontuação de Acessibilidade ao Transporte.

---

## 📞 Suporte e Contato

Para dúvidas, sugestões ou reportar problemas:

- **Documentação Técnica:** `TASM_Methodology_Documentation.md`
- **Arquivo de Issues:** Reporte problemas técnicos
- **Dados Oficiais:** Consulte as fontes primárias mencionadas

---

## 📄 Licença e Uso

Este dashboard foi desenvolvido para fins de análise e planejamento de políticas públicas de transporte.

**Uso Permitido:**
- ✅ Análise acadêmica e de pesquisa
- ✅ Planejamento de políticas públicas
- ✅ Consultas por cidadãos e organizações
- ✅ Compartilhamento com devida atribuição

**Uso Restrito:**
- ⚠️ Decisões críticas devem ser validadas com dados atualizados
- ⚠️ Considerar sempre as limitações documentadas
- ⚠️ Não usar como única fonte para investimentos
- ⚠️ Complementar com dados locais e qualitativos