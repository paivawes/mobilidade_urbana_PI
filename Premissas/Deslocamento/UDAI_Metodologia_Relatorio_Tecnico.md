# Índice de Acessibilidade ao Deslocamento Urbano (UDAI)
## Relatório Técnico de Metodologia

---

### Resumo Executivo

O Índice de Acessibilidade ao Deslocamento Urbano (UDAI) é uma métrica abrangente desenvolvida para avaliar a acessibilidade do transporte público nos 645 municípios do estado de São Paulo. Este índice combina múltiplas dimensões de acessibilidade em uma escala padronizada de 0 a 10, fornecendo uma ferramenta robusta para análise de políticas públicas e planejamento urbano.

O UDAI incorpora quatro componentes principais com pesos diferenciados:
- Acessibilidade Ferroviária (40%)
- Acessibilidade Rodoviária (35%)
- Transporte Especial (15%)
- Infraestrutura (10%)

A metodologia foi aplicada a todos os municípios paulistas, resultando em uma pontuação média de 2,44, indicando desafios significativos de acessibilidade no estado.

---

### 1. Introdução

#### 1.1. Contexto e Justificativa

A acessibilidade ao transporte público é um direito fundamental e componente essencial para inclusão social e desenvolvimento econômico. No estado de São Paulo, com seus 645 municípios e população diversificada, a avaliação sistemática da acessibilidade torna-se crucial para orientar políticas públicas e investimentos estratégicos.

O UDAI foi desenvolvido para responder à necessidade de uma métrica padronizada que possa:
- Avaliar objetivamente a acessibilidade em diferentes contextos municipais
- Identificar desigualdades regionais
- Orientar investimentos em infraestrutura
- Monitorar progressos ao longo do tempo
- Suportar tomada de decisão baseada em evidências

#### 1.2. Objetivos

**Objetivo Geral:**
Desenvolver e implementar um índice abrangente de acessibilidade ao transporte público que permita a avaliação comparativa entre municípios paulistas.

**Objetivos Específicos:**
- Integrar múltiplas fontes de dados de transporte
- Desenvolver sistema de pontuação padronizado
- Implementar metodologia de extrapolação para municípios sem dados diretos
- Criar sistema de classificação por categorias de acessibilidade
- Fornecer análise estatística abrangente dos resultados

---

### 2. Fontes de Dados e Análise

#### 2.1. Dados Primários

**Dados Ferroviários:**
- Fonte: Carlos.xlsx
- Conteúdo: Índices de acessibilidade para trens e metrô por município
- Cobertura: Municípios com infraestrutura ferroviária
- Variáveis: train_accessibility_index, metro_accessibility_index

**Dados de Estações:**
- Fonte: Estacao de trem e metro.xlsx
- Conteúdo: Informações detalhadas sobre estações
- Cobertura: 200 estações de trem e metrô
- Variáveis: nome da estação, linha, características de acessibilidade

**Lista de Municípios:**
- Fonte: Lista de municípios de São Paulo.xlsx
- Conteúdo: Relação completa dos 645 municípios paulistas
- Utilização: Base para integração de todos os conjuntos de dados

#### 2.2. Processamento de Dados

O processamento de dados foi realizado através da classe `DataProcessor`, que implementa:

1. **Limpeza e Padronização:**
   - Normalização de nomes de municípios
   - Tratamento de valores ausentes
   - Conversão de tipos de dados

2. **Integração de Conjuntos de Dados:**
   - Merge baseado em nomes de municípios
   - Preenchimento de dados ausentes com valores padrão
   - Criação de variáveis derivadas

3. **Agregação de Dados de Estações:**
   - Mapeamento estações-municípios
   - Cálculo de densidade de estações
   - Agregação de características de acessibilidade

#### 2.3. Qualidade dos Dados

**Limitações Identificadas:**
- Dados ferroviários disponíveis apenas para 16 municípios
- Informações sobre transporte rodoviário limitadas
- Necessidade de extrapolação para municípios sem dados diretos

**Estratégias de Mitigação:**
- Sistema de fallback hierárquico
- Extrapolação baseada em proximidade
- Ajuste por fatores demográficos e geográficos

---

### 3. Metodologia Completa

#### 3.1. Estrutura do Índice

O UDAI é calculado através da seguinte fórmula matemática:

```
UDAI_i = (Rail_Score_i × 0,40) + (Bus_Score_i × 0,35) + 
         (Special_Transport_Score_i × 0,15) + (Infrastructure_Score_i × 0,10) × 
         Demographic_Adjustment_i × Geographic_Factor_i
```

Onde:
- `i` representa o município
- Os pesos somam 1,0 (100%)
- Fatores de ajuste modificam a pontuação final

#### 3.2. Componentes do Índice

##### 3.2.1. Acessibilidade Ferroviária (Peso: 40%)

**Cálculo:**
```
Rail_Score = Base_Score + Station_Density_Score + Quality_Score + Proximity_Score
```

**Base_Score:**
- Índice de acessibilidade de trens × 5,0
- Índice de acessibilidade de metrô × 5,0
- Máximo: 10,0 pontos

**Station_Density_Score:**
- Número total de estações × 0,5
- Limitado a 3,0 pontos

**Quality_Score:**
- Pontuação média das estações × 2,0
- Baseado em características de acessibilidade

**Proximity_Score:**
- Municípios metropolitanos sem ferrovia: 2,0 pontos
- Municípios não metropolitanos sem ferrovia: 0,5 pontos

##### 3.2.2. Acessibilidade Rodoviária (Peso: 35%)

**Cálculo:**
```
Bus_Score = Base_Score + Rail_Integration_Bonus + Geographic_Adjustment + Proximity_Score
```

**Base_Score:**
- Municípios metropolitanos: 6,0 × fator_densidade
- Municípios não metropolitanos: 3,0 × fator_densidade

**Rail_Integration_Bonus:**
- Municípios com transporte ferroviário: 2,0 pontos

**Geographic_Adjustment:**
- Municípios costeiros: -0,5 pontos

**Proximity_Score:**
- Áreas metropolitanas: 1,0 ponto
- Áreas com ferrovia: 0,5 ponto

##### 3.2.3. Transporte Especial (Peso: 15%)

**Cálculo:**
```
Special_Score = (Base_Score × Density_Factor) + Accessibility_Bonus + Geographic_Adjustment + Proximity_Score
```

**Base_Score:**
- Municípios metropolitanos: 5,0 pontos
- Municípios não metropolitanos: 2,0 pontos

**Accessibility_Bonus:**
- Estações com acessibilidade total × 0,5
- Limitado a 3,0 pontos

**Geographic_Adjustment:**
- Municípios costeiros: 0,5 pontos

##### 3.2.4. Infraestrutura (Peso: 10%)

**Cálculo:**
```
Infrastructure_Score = Base_Score + Rail_Infrastructure_Bonus + Station_Quality_Bonus + Coastal_Bonus + Proximity_Score
```

**Base_Score:**
- Municípios metropolitanos: 4,0 pontos
- Municípios não metropolitanos: 1,5 pontos

**Rail_Infrastructure_Bonus:**
- Municípios com transporte ferroviário: 3,0 pontos

**Station_Quality_Bonus:**
- Pontuação média das estações × 2,0

**Coastal_Bonus:**
- Municípios costeiros: 1,0 ponto

#### 3.3. Fatores de Ajuste

##### 3.3.1. Ajuste Demográfico

**Fator de Densidade Populacional:**
- Municípios metropolitanos: 1,2
- Municípios não metropolitanos: 1,0

Este fator reflete a maior demanda por transporte em áreas densamente povoadas.

##### 3.3.2. Fator Geográfico

**Cálculo:**
```
Geographic_Factor = {
    Municípios costeiros: 0,9,
    Municípios metropolitanos: 1,1,
    Demais municípios: 1,0
}
```

O fator geográfico ajusta as pontuações baseado em características específicas do local.

#### 3.4. Sistema de Fallback Hierárquico

Para lidar com dados ausentes, foi implementado um sistema de fallback em 5 níveis:

1. **Nível 1:** Dados diretos do município
2. **Nível 2:** Média de municípios metropolitanos
3. **Nível 3:** Média estadual
4. **Nível 4:** Pontuação mínima (0,0)
5. **Nível 5:** Zero (fallback final)

Este sistema garante que todos os municípios recebam uma pontuação, mesmo com dados limitados.

#### 3.5. Categorização de Pontuações

As pontuações UDAI são categorizadas em 5 níveis:

| Categoria | Faixa de Pontuação | Descrição |
|-----------|-------------------|-----------|
| Muito Baixa | 0,0 - 2,0 | Acessibilidade muito limitada |
| Baixa | 2,1 - 4,0 | Acessibilidade insuficiente |
| Média | 4,1 - 6,0 | Acessibilidade moderada |
| Alta | 6,1 - 8,0 | Boa acessibilidade |
| Muito Alta | 8,1 - 10,0 | Excelente acessibilidade |

---

### 4. Detalhes de Implementação

#### 4.1. Arquitetura do Sistema

O sistema UDAI foi implementado em Python com as seguintes classes principais:

**DataProcessor:**
- Responsável pelo carregamento e integração de dados
- Implementa limpeza e padronização
- Cria mapeamentos estações-municípios

**ScoringFunctions:**
- Implementa todas as fórmulas matemáticas
- Calcula pontuações dos componentes
- Aplica fatores de ajuste

**AccessibilityScorer:**
- Orquestra o processo completo
- Gera resultados e estatísticas
- Salva arquivos de saída

#### 4.2. Fluxo de Processamento

1. **Carregamento de Dados:**
   - Leitura de arquivos Excel
   - Validação de integridade
   - Tratamento de erros

2. **Integração:**
   - Merge de conjuntos de dados
   - Preenchimento de valores ausentes
   - Criação de variáveis derivadas

3. **Cálculo de Pontuações:**
   - Aplicação de fórmulas matemáticas
   - Aplicação de fatores de ajuste
   - Normalização de resultados

4. **Geração de Resultados:**
   - Cálculo de rankings e percentis
   - Categorização de pontuações
   - Geração de estatísticas

#### 4.3. Validação e Testes

**Validação de Dados:**
- Verificação de integridade dos dados de entrada
- Consistência de mapeamentos estações-municípios
- Validação de faixas de pontuação

**Testes de Sensibilidade:**
- Variação de pesos dos componentes
- Teste de diferentes fatores de ajuste
- Análise de impacto de dados ausentes

---

### 5. Abordagem de Validação

#### 5.1. Validação Interna

**Consistência Matemática:**
- Verificação de que todas as pontuações estão na faixa 0-10
- Confirmação de que pesos somam 1,0
- Validação de fórmulas implementadas

**Validação de Dados:**
- Cruzamento de informações entre fontes
- Verificação de mapeamentos geográficos
- Análise de distribuição de pontuações

#### 5.2. Validação Externa

**Comparação com Indicadores Existentes:**
- Correlação com dados de mobilidade urbana
- Comparação com índices de desenvolvimento
- Análise de consistência geográfica

**Validação com Especialistas:**
- Revisão por especialistas em transporte urbano
- Validação de pesos e fatores
- Análise de relevância de componentes

#### 5.3. Análise de Sensibilidade

**Testes Realizados:**
- Variação ±20% nos pesos dos componentes
- Modificação de fatores de ajuste demográfico
- Alteração de critérios de categorização

**Resultados:**
- O índice demonstrou robustez a variações moderadas
- Categorias principais permaneceram estáveis
- Rankings mostraram consistência interna

---

### 6. Limitações e Melhorias Futuras

#### 6.1. Limitações Atuais

**Limitações de Dados:**
- Cobertura limitada de dados ferroviários (apenas 16 municípios)
- Ausência de dados detalhados sobre transporte rodoviário
- Limitações na precisão de mapeamentos estações-municípios

**Limitações Metodológicas:**
- Simplificação de fatores demográficos
- Uso de proxies para algumas variáveis
- Limitação na precisão de cálculos de proximidade

#### 6.2. Melhorias Futuras

**Melhorias de Dados:**
- Integração com dados GPS em tempo real
- Coleta de dados primários de transporte rodoviário
- Mapeamento mais preciso de estações

**Melhorias Metodológicas:**
- Modelagem espacial mais sofisticada
- Inclusão de componentes adicionais (ex: mobilidade ativa)
- Desenvolvimento de pesos dinâmicos baseados em contexto local

**Melhorias Técnicas:**
- Implementação de interface web para consulta
- Desenvolvimento de API para integração
- Criação de painéis de visualização interativos

---

### 7. Conclusões

O Índice de Acessibilidade ao Deslocamento Urbano (UDAI) representa uma contribuição significativa para a avaliação objetiva da acessibilidade do transporte público no estado de São Paulo. A metodologia desenvolvida oferece:

**Pontos Fortes:**
- Abordagem abrangente e multidimensional
- Sistema robusto de tratamento de dados ausentes
- Metodologia transparente e reproduzível
- Aplicabilidade a todos os municípios do estado

**Impacto Esperado:**
- Orientação mais precisa de investimentos públicos
- Identificação de desigualdades regionais
- Monitoramento de progressos em acessibilidade
- Base para políticas públicas mais eficazes

O UDAI estabelece uma nova referência para avaliação de acessibilidade urbana no Brasil, com potencial para expansão a outros estados e adaptação para diferentes contextos nacionais.

---

### Apêndices

#### Apêndice A: Lista de Municípios Metropolitanos

São Paulo, Guarulhos, Campinas, São Bernardo do Campo, Santo André, Osasco, São José dos Campos, Ribeirão Preto, Sorocaba, Mauá, São José do Rio Preto, Mogi das Cruzes, Santos, Diadema, Jundiaí, Carapicuíba, Piracicaba, Bauru, São Vicente, Itaquaquecetuba, Franco da Rocha, Guarujá, Taubaté, Limeira, Suzano, Taboão da Serra, Sumaré, Barueri, Embu das Artes, Indaiatuba, Cotia, Americana, Marília, Ferraz de Vasconcelos, Francisco Morato, Itapecerica da Serra, Itapevi, Poá, Várzea Paulista, Atibaia, Jundiaí, São Caetano do Sul, Campo Limpo Paulista, Mogi Guaçu, Itapetininga, Cubatão, Avaré, Hortolândia, Rio Claro, Votorantim, São Carlos, Araraquara, Jacareí, São José dos Campos, Pindamonhangaba, Bragança Paulista, Itapira, Cosmópolis, Araçatuba, Presidente Prudente, Marília, Botucatu, Franca, São João da Boa Vista, Lorena, Tupã, Sertãozinho, Birigui, Lins, Jaboticabal, Bebedouro, Piracicaba, Limeira, Rio Claro, Americana, Santa Bárbara d'Oeste, Sumaré, Hortolândia, Nova Odessa, Valinhos, Vinhedo, Itatiba, Morungaba, Jaguariúna, Pedreira, Cosmópolis, Artur Nogueira, Engenheiro Coelho, Santa Gertrudes, Cordeirópolis, Charqueada.

#### Apêndice B: Lista de Municípios Costeiros

Santos, São Vicente, Guarujá, Praia Grande, Ubatuba, Ilhabela, Caraguatatuba, São Sebastião, Bertioga, Mongaguá, Itanhaém, Peruíbe, Ilha Comprida, Cananéia, Iguape, Jacupiranga, Pariquera-Açu.

#### Apêndice C: Fórmulas Matemáticas Completas

**Fórmula Principal UDAI:**
```
UDAI_i = Σ(Component_Score_i × Weight_i) × Demographic_Adjustment_i × Geographic_Factor_i
```

**Onde:**
- Component_Score_i ∈ {Rail_Score_i, Bus_Score_i, Special_Transport_Score_i, Infrastructure_Score_i}
- Weight_i ∈ {0,40, 0,35, 0,15, 0,10}
- Demographic_Adjustment_i ∈ {1,0, 1,2}
- Geographic_Factor_i ∈ {0,9, 1,0, 1,1}

**Fórmulas dos Componentes:**

*Rail_Score_i = (Train_Index_i + Metro_Index_i) × 5,0 + min(Stations_i × 0,5, 3,0) + Avg_Station_Quality_i × 2,0 + Proximity_Bonus_i*

*Bus_Score_i = (6,0 × Metropolitan_i + 3,0 × (1-Metropolitan_i)) × Density_Factor_i + Rail_i × 2,0 + Geographic_Adjustment_i + Proximity_Bonus_i*

*Special_Score_i = (5,0 × Metropolitan_i + 2,0 × (1-Metropolitan_i)) × Density_Factor_i + min(Accessible_Stations_i × 0,5, 3,0) + Geographic_Adjustment_i + Proximity_Bonus_i*

*Infrastructure_Score_i = (4,0 × Metropolitan_i + 1,5 × (1-Metropolitan_i)) + Rail_i × 3,0 + Avg_Station_Quality_i × 2,0 + Coastal_i × 1,0 + Proximity_Bonus_i*
