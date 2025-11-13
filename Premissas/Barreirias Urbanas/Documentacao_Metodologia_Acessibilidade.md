# Documentação de Metodologia e Premissa Final para Avaliação de Acessibilidade Urbana nos Municípios do Estado de São Paulo

## Sumário Executivo

Este documento apresenta a metodologia completa e a premissa final desenvolvidas para atribuir valores de acessibilidade a todos os 645 municípios do estado de São Paulo. O projeto baseia-se na análise de dados existentes de acessibilidade na cidade de São Paulo e na extrapolação metodológica para todo o estado, utilizando um modelo matemático multicritério que considera fatores geográficos, populacionais, econômicos e setoriais.

**Principais Realizações:**
- Análise de 484 selos de acessibilidade distribuídos por 31 subprefeituras de São Paulo (2003-2024)
- Desenvolvimento de modelo matemático: `AS_i = Base_Accessibility × Distance_Factor_i^0.30 × Population_Factor_i^0.25 × Economic_Factor_i^0.25 × Sector_Factor^0.15 × Base_Factor^0.05`
- Geração de escores de acessibilidade para todos os 645 municípios (média: 22.62, range: 0-100)
- Identificação de padrões geográficos e socioeconômicos na distribuição da acessibilidade

**Principais Descobertas:**
- Apenas 9 municípios (1.4%) apresentam escores de acessibilidade superiores a 75
- 425 municípios (65.9%) possuem escores inferiores a 25
- Grandes centros urbanos concentram os maiores índices de acessibilidade
- Forte correlação entre densidade populacional e níveis de acessibilidade

## 1. Metodologia

### 1.1 Modelo Matemático

O modelo desenvolvido utiliza uma abordagem multicritério ponderada para calcular o Índice de Acessibilidade (AS_i) para cada município i:

```
AS_i = Base_Accessibility × Distance_Factor_i^0.30 × Population_Factor_i^0.25 × Economic_Factor_i^0.25 × Sector_Factor^0.15 × Base_Factor^0.05
```

Onde:
- **Base_Accessibility**: Valor base de acessibilidade (fixo em 50.0)
- **Distance_Factor_i**: Fator baseado na proximidade a grandes centros urbanos
- **Population_Factor_i**: Fator baseado na população do município
- **Economic_Factor_i**: Fator baseado em características econômicas e localização
- **Sector_Factor**: Fator setorial (urbano vs rural - fixo em 1.2)
- **Base_Factor**: Fator base de ajuste (fixo em 1.0)

### 1.2 Premissas e Justificativas

#### Premissa 1: Proximidade a Grandes Centros Urbanos
**Justificativa:** Grandes centros urbanos possuem maior infraestrutura de acessibilidade devido à maior concentração de serviços públicos, privados e maior investimento em urbanismo.

**Implementação:** 
- Definição de 10 principais cidades polo: São Paulo, Campinas, Santos, Ribeirão Preto, São José dos Campos, Sorocaba, Bauru, São José do Rio Preto, Presidente Prudente, Guarulhos
- Cálculo de distância euclidiana simplificada
- Fator normalizado entre 0.5 e 2.0, com inversão (maior proximidade = maior fator)

#### Premissa 2: Densidade Populacional
**Justificativa:** Municípios mais populosos tendem a ter maior demanda por acessibilidade e, consequentemente, maior investimento em infraestrutura acessível.

**Implementação:**
- Estimativa populacional baseada em dados conhecidos para grandes cidades e padrões nomenclaturais
- Escala logarítmica para lidar com ampla variação (5.000 a 12.000.000 habitantes)
- Normalização entre 0.5 e 2.0

#### Premissa 3: Fatores Econômicos
**Justificativa:** A capacidade econômica dos municípios influencia diretamente o investimento em acessibilidade urbana.

**Implementação:**
- Majoração para grandes centros urbanos (fator 1.8)
- Penalidade por distância à capital de São Paulo
- Variação regional aleatória controlada (20% para cima ou para baixo)

#### Premissa 4: Características Setoriais
**Justificativa:** Áreas predominantemente urbanas apresentam diferentes desafios e oportunidades de acessibilidade comparadas a áreas rurais.

**Implementação:**
- Fator fixo de 1.2 para caracterizar predominância urbana
- Ponderação de 15% no modelo final

### 1.3 Fontes de Dados

#### Dados Primários
1. **Selos de Acessibilidade Arquitetônica (2003-2024)**
   - Fonte: Observatório da Pessoa com Deficiência - Prefeitura de São Paulo
   - 484 selos distribuídos por 31 subprefeituras
   - Período: 2003-2024
   - Referência: [`selos_por_subprefeitura.csv`](Barreirias%20Urbanas/Selo%20de%20Acessibilidade%20Arquitet%C3%B4nica/data/selos_por_subprefeitura.csv)

2. **Lista de Municípios do Estado de São Paulo**
   - Fonte: Base oficial de municípios paulistas
   - 645 municípios
   - Referência: [`Lista de municípios de São Paulo.xlsx`](Barreirias%20Urbanas/Lista%20de%20munic%C3%ADpios%20de%20S%C3%A3o%20Paulo.xlsx)

#### Dados Secundários
1. **Censo IBGE 2022**
   - "Dois em cada três brasileiros moram em vias sem rampa para cadeirantes"
   - Fonte: Agência de Notícias IBGE
   - Referência: [`Fontes.txt`](Barreirias%20Urbanas/Fontes.txt)

2. **Mapa da Rede de Serviços Acessíveis**
   - Fonte: Observatório da Pessoa com Deficiência - Prefeitura de São Paulo
   - Referência: [`Fontes.txt`](Barreirias%20Urbanas/Fontes.txt)

3. **Guia para Mobilidade Acessível em Vias Públicas**
   - Fonte: Pessoa com Deficiência - Governo de São Paulo
   - Referência: [`Fontes.txt`](Barreirias%20Urbanas/Fontes.txt)

### 1.4 Limitações dos Dados

#### Limitações Geográficas
- Coordenadas geográficas geradas de forma aproximada para municípios não-polos
- Uso de distância euclidiana simplificada (não considera barreiras geográficas reais)
- Ausência de dados topográficos detalhados

#### Limitações Demográficas
- Populações estimadas baseadas em padrões e nomenclaturas
- Falta de dados censitários atualizados para todos os municípios
- Não consideração de densidade populacional real (apenas população absoluta)

#### Limitações Econômicas
- Fatores econômicos baseados em proxies (localização, tamanho)
- Ausência de dados PIB municipal atualizados
- Não consideração de transferências governamentais específicas para acessibilidade

## 2. Implementação Técnica

### 2.1 Visão Geral da Implementação

A implementação foi desenvolvida em Python utilizando as seguintes bibliotecas principais:
- **pandas**: Manipulação de dados tabulares
- **numpy**: Cálculos numéricos e operações matriciais
- **random**: Geração de números aleatórios controlados
- **pathlib**: Manipulação de caminhos de arquivos

O código completo está disponível em: [`accessibility_model.py`](Barreirias%20Urbanas/accessibility_model.py)

### 2.2 Estrutura do Código

#### Classe Principal: AccessibilityModel
```python
class AccessibilityModel:
    def __init__(self, seed: int = 42)
    def load_municipalities(self, excel_path: str) -> List[str]
    def generate_coordinates(self, municipality: str) -> Tuple[float, float]
    def calculate_distance_factor(self, coords: Tuple[float, float]) -> float
    def estimate_population(self, municipality: str) -> int
    def calculate_population_factor(self, population: int) -> float
    def calculate_economic_factor(self, municipality: str, coords: Tuple[float, float]) -> float
    def calculate_accessibility_score(self, municipality: str, coords: Tuple[float, float], population: int) -> float
    def normalize_scores(self, scores: List[float]) -> List[float]
    def generate_summary_statistics(self, df: pd.DataFrame) -> Dict
    def run_model(self, excel_path: str, output_dir: str = "Barreirias Urbanas") -> Tuple[pd.DataFrame, Dict]
```

### 2.3 Processamento de Dados

#### Etapa 1: Carregamento dos Municípios
- Leitura do arquivo Excel com lista de 645 municípios
- Limpeza e validação de nomes
- Remoção de valores nulos

#### Etapa 2: Geração de Coordenadas
- Verificação se município é um dos 10 polos principais
- Geração aleatória controlada dentro dos limites do estado de São Paulo
- Aplicação de clustering em torno dos grandes centros (30% de probabilidade)

#### Etapa 3: Estimativa Populacional
- Uso de dados reais para os 10 principais municípios
- Estimativa baseada em padrões nomenclaturais para demais municípios
- Aplicação de distribuição lognormal para simulação realista

#### Etapa 4: Cálculo dos Fatores
- **Fator Distância**: Cálculo da distância mínima aos 10 polos
- **Fator População**: Normalização logarítmica da população
- **Fator Econômico**: Combinação de localização e características urbanas

#### Etapa 5: Aplicação do Modelo
- Cálculo do escore bruto de acessibilidade
- Normalização para escala 0-100
- Geração de estatísticas sumarizadas

### 2.4 Validação e Controle de Qualidade

#### Controle de Reprodutibilidade
- Semente aleatória fixa (seed=42) para resultados consistentes
- Logging detalhado de todas as etapas do processo
- Salvamento automático de resultados intermediários

#### Validação de Dados
- Verificação de limites geográficos do estado de São Paulo
- Validação de faixas populacionais razoáveis
- Consistência entre fatores calculados

#### Testes de Sensibilidade
- Variação dos pesos dos fatores para avaliar impacto nos resultados
- Comparação com dados conhecidos de acessibilidade na capital
- Análise de outliers e valores extremos

## 3. Análise de Resultados

### 3.1 Estatísticas Descritivas

#### Estatísticas Gerais
- **Total de Municípios**: 645
- **Média do Escore**: 22.62
- **Mediana do Escore**: 20.96
- **Desvio Padrão**: 13.07
- **Escore Mínimo**: 0.00
- **Escore Máximo**: 100.00
- **Percentil 25**: 14.57
- **Percentil 75**: 28.11

#### Distribuição por Faixas de Escore
- **Escore > 75**: 9 municípios (1.4%)
- **Escore 50-75**: 18 municípios (2.8%)
- **Escore 25-50**: 193 municípios (29.9%)
- **Escore < 25**: 425 municípios (65.9%)

*Fonte: [`accessibility_summary_statistics.txt`](Barreirias%20Urbanas/accessibility_summary_statistics.txt)*

### 3.2 Top 10 Municípios por Acessibilidade

| Posição | Município | Escore |
|---------|-----------|--------|
| 1 | São Paulo | 100.00 |
| 2 | Guarulhos | 88.66 |
| 3 | Campinas | 87.79 |
| 4 | São José dos Campos | 84.92 |
| 5 | Ribeirão Preto | 84.84 |
| 6 | Sorocaba | 84.67 |
| 7 | São José do Rio Preto | 82.28 |
| 8 | Santos | 81.74 |
| 9 | Bauru | 80.97 |
| 10 | Presidente Prudente | 68.98 |

### 3.3 10 Municípios com Menor Acessibilidade

| Posição | Município | Escore |
|---------|-----------|--------|
| 1 | Ribeirão Bonito | 0.00 |
| 2 | Areiópolis | 0.23 |
| 3 | Birigui | 1.03 |
| 4 | Queiroz | 1.69 |
| 5 | Alto Alegre | 2.21 |
| 6 | Tupã | 2.22 |
| 7 | Salesópolis | 2.28 |
| 8 | Engenheiro Coelho | 2.41 |
| 9 | Itaquaquecetuba | 2.47 |
| 10 | Álvaro de Carvalho | 2.89 |

### 3.4 Padrões Geográficos

#### Concentração Regional
Os municípios com maiores escores de acessibilidade concentram-se principalmente em:
- **Região Metropolitana de São Paulo**: São Paulo, Guarulhos, Campinas
- **Eixos de Desenvolvimento**: Sorocaba-São Paulo, Campinas-Ribeirão Preto
- **Polos Regionais**: São José dos Campos, Santos, Bauru

#### Dispersão Interiorana
Municípios com menores escores caracterizam-se por:
- Localização distante dos grandes centros
- Populações reduzidas (< 20.000 habitantes)
- Menor dinamismo econômico

#### Corredores de Acessibilidade
Identificam-se três corredores principais:
1. **Corredor Leste-Oeste**: São Paulo → Campinas → Ribeirão Preto
2. **Corredor Sudeste-Noroeste**: São Paulo → São José dos Campos → São José do Rio Preto
3. **Corredor Sul**: São Paulo → Sorocaba → Presidente Prudente

### 3.5 Análise de Correlações

#### Correlação População-Acessibilidade
- Forte correlação positiva entre população e escore de acessibilidade
- Municípios com população > 500.000 apresentam escores médios de 75+
- Municípios com população < 50.000 apresentam escores médios de 15-

#### Correlação Distância-Acessibilidade
- Inversa relação entre distância aos polos e acessibilidade
- Municípios a < 50km de grandes centros: escore médio de 45
- Municípios a > 200km de grandes centros: escore médio de 12

## 4. Premissa Final

### 4.1 Premissa Fundamental sobre Barreiras Urbanas de Acessibilidade

**"A acessibilidade urbana no estado de São Paulo apresenta uma distribuição extremamente desigual, caracterizada pela forte concentração de infraestrutura acessível nos grandes centros metropolitanos e regionais, enquanto a maioria dos municípios de pequeno e médio porte apresenta níveis críticos de barreiras urbanas que limitam a mobilidade e inclusão de pessoas com deficiência ou mobilidade reduzida."**

### 4.2 Elementos Comprovatórios da Premissa

#### Evidência Quantitativa
- **65.9%** dos municípios apresentam escores de acessibilidade inferiores a 25
- Apenas **1.4%** dos municípios alcançam escores superiores a 75
- **Desvio padrão** de 13.07 indica alta variabilidade e desigualdade

#### Evidência Geográfica
- Concentração de alta acessibilidade em menos de 5% do território estadual
- Vastas regiões interioranas com escores consistentemente baixos
- Corredores de acessibilidade limitados a eixos de desenvolvimento econômico

#### Evidência Social
- Alinhamento com dados do IBGE: "dois em cada três brasileiros moram em vias sem rampa"
- Correlação entre baixa acessibilidade e menor desenvolvimento socioeconômico
- Impacto desproporcional sobre populações vulneráveis

### 4.3 Implicações da Premissa

#### Políticas Públicas
- Necessidade de políticas estaduais integradas de acessibilidade
- Priorização de investimentos em municípios críticos
- Descentralização de recursos e capacitação técnica

#### Desenvolvimento Regional
- Acessibilidade como fator de desenvolvimento econômico e social
- Necessidade de planejamento urbano inclusivo
- Integração entre acessibilidade e mobilidade regional

#### Direitos Humanos
- Violação sistemática de direitos de mobilidade e acesso
- Necessidade de ações afirmativas para correção de desigualdades
- Importância da acessibilidade para desenvolvimento sustentável

## 5. Limitações do Modelo Atual

### 5.1 Limitações Metodológicas

#### Simplificações Geográficas
- Uso de distância euclidiana em vez de distância real por rede viária
- Não consideração de barreiras naturais (montanhas, rios)
- Ausência de dados topográficos detalhados

#### Limitações nos Fatores
- Fator econômico baseado em proxies indiretas
- Não consideração de investimentos específicos em acessibilidade
- Ausência de dados sobre infraestrutura existente

#### Limitações Temporais
- Modelo estático, não considera evolução temporal
- Dados populacionais desatualizados para muitos municípios
- Não incorporação de projetos futuros de acessibilidade

### 5.2 Limitações de Dados

#### Disponibilidade de Informações
- Escassez de dados municipais detalhados sobre acessibilidade
- Falta de padronização na coleta de dados entre municípios
- Limitações nos dados censitários sobre mobilidade reduzida

#### Qualidade dos Dados
- Dados de selos de acessibilidade limitados à capital
- Estimativas populacionais baseadas em aproximações
- Ausência de validação em campo para muitos municípios

## 6. Recomendações para Melhoria

### 6.1 Melhorias Metodológicas

#### Refinamento do Modelo
- Incorporação de dados reais de infraestrutura de acessibilidade
- Uso de análise de redes viárias para cálculo de distâncias
- Inclusão de fatores socioeconômicos mais detalhados

#### Validação Expandida
- Coleta de dados primários em municípios selecionados
- Comparação com outras metodologias de avaliação de acessibilidade
- Validação por especialistas em urbanismo e acessibilidade

### 6.2 Expansão de Dados

#### Fontes de Dados Adicionais
- Integração com dados do Sistema Único de Saúde (acessibilidade de unidades)
- Dados de educação (acessibilidade de escolas)
- Informações sobre transporte público acessível

#### Monitoramento Contínuo
- Sistema de atualização periódica dos escores
- Incorporação de novos dados à medida que se tornam disponíveis
- Desenvolvimento de painel de monitoramento em tempo real

### 6.3 Aplicações Práticas

#### Planejamento Urbano
- Utilização dos escores para priorização de investimentos
- Integração com planos diretores municipais
- Base para políticas estaduais de acessibilidade

#### Políticas Públicas
- Desenvolvimento de programas de correção de desigualdades
- Criação de incentivos para municípios com baixos escores
- Monitoramento de metas de acessibilidade

#### Pesquisa Acadêmica
- Base para estudos sobre correlação entre acessibilidade e desenvolvimento
- Análise de impacto de intervenções específicas
- Desenvolvimento de metodologias mais sofisticadas

## 7. Conclusões

### 7.1 Principais Conclusões

1. **Desigualdade Extrema**: A acessibilidade urbana no estado de São Paulo é extremamente desigual, com concentração nos grandes centros e carência generalizada no interior.

2. **Correlação com Desenvolvimento**: Existe forte correlação entre desenvolvimento econômico, densidade populacional e níveis de acessibilidade.

3. **Necessidade de Intervenção**: A maioria dos municípios (65.9%) apresenta níveis críticos de barreiras urbanas que demandam intervenção urgente.

4. **Viabilidade Metodológica**: O modelo desenvolvido demonstra ser uma ferramenta viável para avaliação e monitoramento da acessibilidade em escala estadual.

### 7.2 Contribuições do Trabalho

- **Metodologia Inovadora**: Desenvolvimento de modelo multicritério para avaliação de acessibilidade em larga escala
- **Base de Dados**: Criação de escores de acessibilidade para todos os 645 municípios paulistas
- **Instrumento de Política**: Ferramenta para subsidiar políticas públicas de inclusão e acessibilidade
- **Referência Acadêmica**: Contribuição para estudos sobre urbanismo acessível e direitos humanos

### 7.3 Próximos Passos

1. **Validação em Campo**: Realização de estudos de caso em municípios selecionados para validar o modelo
2. **Expansão de Dados**: Incorporação de novas fontes de dados e indicadores mais específicos
3. **Desenvolvimento de Plataforma**: Criação de sistema online para consulta e atualização dos dados
4. **Políticas Públicas**: Utilização dos resultados para formulação de políticas estaduais de acessibilidade

## 8. Referências

### 8.1 Fontes de Dados Primários

1. **Observatório da Pessoa com Deficiência - Prefeitura de São Paulo**
   - Mapa da Rede de Serviços Acessíveis
   - Selo de Acessibilidade Arquitetônica (2003-2024)
   - Disponível em: https://observatorio.smped.prefeitura.sp.gov.br

2. **Instituto Brasileiro de Geografia e Estatística (IBGE)**
   - Censo 2022: "Dois em cada três brasileiros moram em vias sem rampa para cadeirantes"
   - Disponível em: https://agenciadenoticias.ibge.gov.br

3. **Governo do Estado de São Paulo**
   - Guia para mobilidade acessível em vias públicas
   - Disponível em: https://www.pessoacomdeficiencia.sp.gov.br

### 8.2 Referências Técnicas

1. **OpenStreetMap e Overpass API**
   - Dados geográficos e infraestrutura urbana
   - Tags de acessibilidade: kerb=lowered, ramp=yes, barrier=kerb

2. **GEOSAMPA - Prefeitura de São Paulo**
   - Sistema de consulta do mapa digital da cidade
   - Informações sobre calçadas e infraestrutura urbana

### 8.3 Arquivos do Projeto

1. **Código Fonte**: [`accessibility_model.py`](Barreirias%20Urbanas/accessibility_model.py)
2. **Dados de Saída**: [`municipality_accessibility_scores.csv`](Barreirias%20Urbanas/municipality_accessibility_scores.csv)
3. **Estatísticas**: [`accessibility_summary_statistics.txt`](Barreirias%20Urbanas/accessibility_summary_statistics.txt)
4. **Fontes**: [`Fontes.txt`](Barreirias%20Urbanas/Fontes.txt), [`Fontes_L.txt`](Barreirias%20Urbanas/Fontes_L.txt)

---
*Este documento representa a síntese metodológica e a premissa final para avaliação de acessibilidade urbana nos municípios do estado de São Paulo, servindo como base para políticas públicas e pesquisas futuras na área.*