# Índice de Acessibilidade ao Deslocamento Urbano (UDAI)
## Documentação Técnica e Guia de Uso

---

### Visão Geral

O Índice de Acessibilidade ao Deslocamento Urbano (UDAI) é um sistema abrangente desenvolvido para avaliar e quantificar a acessibilidade do transporte público nos 645 municípios do estado de São Paulo. Este projeto implementa uma metodologia multidimensional que combina diferentes modais de transporte em uma escala padronizada de 0 a 10.

### Estrutura do Projeto

```
Deslocamento/
├── data_processor.py              # Processamento e integração de dados
├── scoring_functions.py           # Cálculo das pontuações UDAI
├── accessibility_scorer.py        # Orquestrador principal do sistema
├── UDAI_Metodologia_Relatorio_Tecnico.md  # Documentação metodológica
├── UDAI_Resultados_Analise.md     # Análise de resultados
├── README_Deslocamento.md         # Este arquivo
├── Carlos.xlsx                    # Dados de acessibilidade ferroviária
├── Estacao de trem e metro.xlsx   # Dados detalhados de estações
├── Lista de municípios de São Paulo.xlsx  # Lista completa de municípios
├── UDAI_Scores_Complete.csv       # Resultados completos da análise
├── UDAI_Summary_Statistics.json   # Estatísticas resumidas
├── UDAI_Visualization_Data.json   # Dados para visualização
└── udai_scoring.log               # Log de execução
```

---

### Arquitetura do Sistema

#### Componentes Principais

**1. DataProcessor (`data_processor.py`)**
- Responsável pelo carregamento e integração de todas as fontes de dados
- Implementa limpeza, padronização e validação de dados
- Cria mapeamentos entre estações e municípios
- Gera dataset integrado para análise

**2. ScoringFunctions (`scoring_functions.py`)**
- Implementa todas as fórmulas matemáticas do UDAI
- Calcula pontuações dos quatro componentes principais
- Aplica fatores de ajuste demográficos e geográficos
- Implementa sistema de fallback hierárquico

**3. AccessibilityScorer (`accessibility_scorer.py`)**
- Orquestra o processo completo de análise
- Gera resultados, estatísticas e dados de visualização
- Implementa interface principal para execução
- Salva arquivos de saída em múltiplos formatos

#### Fluxo de Processamento

```mermaid
graph TD
    A[Carregar Dados] --> B[Integrar Datasets]
    B --> C[Calcular Componentes]
    C --> D[Aplicar Fatores de Ajuste]
    D --> E[Gerar UDAI Final]
    E --> F[Calcular Rankings]
    F --> G[Gerar Estatísticas]
    G --> H[Salvar Resultados]
```

---

### Instalação e Configuração

#### Pré-requisitos

- Python 3.8 ou superior
- Bibliotecas necessárias:
  ```bash
  pip install pandas numpy openpyxl
  ```

#### Configuração do Ambiente

1. **Clone o repositório:**
   ```bash
   cd /home/mateuslima/PI/Premissas/Deslocamento
   ```

2. **Verifique os arquivos de dados:**
   - `Carlos.xlsx`
   - `Estacao de trem e metro.xlsx`
   - `Lista de municípios de São Paulo.xlsx`

3. **Execute a análise completa:**
   ```bash
   python accessibility_scorer.py
   ```

---

### Guia de Uso

#### Execução Rápida

Para executar a análise completa do UDAI:

```python
from accessibility_scorer import AccessibilityScorer

# Inicializar o sistema
scorer = AccessibilityScorer()

# Executar análise completa
results_file, summary_file, viz_file = scorer.run_complete_analysis()

print(f"Resultados salvos em: {results_file}")
print(f"Estatísticas em: {summary_file}")
print(f"Dados de visualização em: {viz_file}")
```

#### Uso Avançado

**1. Carregar Dados Manualmente:**
```python
# Carregar apenas dados específicos
scorer = AccessibilityScorer()
scorer.load_all_data()
```

**2. Calcular Pontuações:**
```python
# Calcular apenas as pontuações
results = scorer.calculate_scores()
print(f"Pontuação média UDAI: {results['udai_score'].mean():.2f}")
```

**3. Gerar Estatísticas Personalizadas:**
```python
# Gerar estatísticas detalhadas
stats = scorer.generate_summary_statistics()
print(f"Municípios com ferrovia: {stats['municipality_breakdown']['with_rail_transport']}")
```

**4. Criar Dados para Visualização:**
```python
# Preparar dados para gráficos
viz_data = scorer.create_visualization_data()
```

---

### Estrutura de Dados

#### Arquivos de Entrada

**1. Carlos.xlsx**
- Contém índices de acessibilidade ferroviária
- Colunas principais:
  - `municipality`: Nome do município
  - `train_accessibility_index`: Índice de acessibilidade de trens
  - `metro_accessibility_index`: Índice de acessibilidade de metrô

**2. Estacao de trem e metro.xlsx**
- Informações detalhadas sobre estações
- Colunas principais:
  - `station_name`: Nome da estação
  - `line`: Linha de transporte
  - `municipality`: Município de localização
  - `accessibility_features`: Características de acessibilidade

**3. Lista de municípios de São Paulo.xlsx**
- Relação completa dos 645 municípios
- Colunas principais:
  - `municipality_id`: ID único
  - `municipality`: Nome do município
  - `region`: Região administrativa

#### Arquivos de Saída

**1. UDAI_Scores_Complete.csv**
- Resultados completos para todos os municípios
- Contém pontuações, rankings, percentis e metadados
- Formato: CSV com encoding UTF-8

**2. UDAI_Summary_Statistics.json**
- Estatísticas agregadas da análise
- Distribuições, médias, correlações
- Formato: JSON estruturado

**3. UDAI_Visualization_Data.json**
- Dados preparados para visualização
- Histogramas, rankings, análises geográficas
- Formato: JSON aninhado

---

### Metodologia de Cálculo

#### Fórmula Principal

```
UDAI_i = (Rail_Score_i × 0,40) + (Bus_Score_i × 0,35) + 
         (Special_Transport_Score_i × 0,15) + (Infrastructure_Score_i × 0,10) × 
         Demographic_Adjustment_i × Geographic_Factor_i
```

#### Componentes

**1. Acessibilidade Ferroviária (40%)**
- Baseado em índices de trens e metrô
- Considera densidade de estações
- Inclui qualidade da infraestrutura

**2. Acessibilidade Rodoviária (35%)**
- Baseado em status metropolitano
- Considera integração com ferrovias
- Ajustado por fatores geográficos

**3. Transporte Especial (15%)**
- Foco em acessibilidade para PCD
- Considera estações adaptadas
- Ajustado por densidade populacional

**4. Infraestrutura (10%)**
- Avaliação geral de infraestrutura
- Considera características urbanas
- Inclui fatores costeiros

#### Sistema de Fallback

Para lidar com dados ausentes:

1. **Nível 1:** Dados diretos do município
2. **Nível 2:** Média de municípios metropolitanos
3. **Nível 3:** Média estadual
4. **Nível 4:** Pontuação mínima (0,0)
5. **Nível 5:** Zero (fallback final)

---

### Análise de Resultados

#### Categorias de Acessibilidade

| Categoria | Faixa | Descrição | % Municípios |
|-----------|-------|-----------|--------------|
| Muito Baixa | 0,0 - 2,0 | Acessibilidade muito limitada | 89,6% |
| Baixa | 2,1 - 4,0 | Acessibilidade insuficiente | 7,3% |
| Média | 4,1 - 6,0 | Acessibilidade moderada | 1,9% |
| Alta | 6,1 - 8,0 | Boa acessibilidade | 0,9% |
| Muito Alta | 8,1 - 10,0 | Excelente acessibilidade | 0,3% |

#### Estatísticas Principais

- **Pontuação Média:** 2,44
- **Pontuação Mediana:** 1,70
- **Desvio Padrão:** 2,18
- **Municípios com Ferrovia:** 16 (2,5%)
- **Municípios Metropolitanos:** 39 (6,0%)

#### Top Municípios

1. **Barueri** - 10,00 (Muito Alta)
2. **Carapicuíba** - 10,00 (Muito Alta)
3. **Franco da Rocha** - 10,00 (Muito Alta)
4. **Ferraz de Vasconcelos** - 9,90 (Muito Alta)
5. **Campo Limpo Paulista** - 9,90 (Muito Alta)

---

### Personalização e Extensão

#### Modificação de Pesos

Para ajustar os pesos dos componentes:

```python
from scoring_functions import ScoringFunctions

# Criar função personalizada
custom_weights = {
    'rail_accessibility': 0.35,    # Reduzir de 40% para 35%
    'bus_accessibility': 0.40,     # Aumentar de 35% para 40%
    'special_transport': 0.15,     # Manter 15%
    'infrastructure': 0.10         # Manter 10%
}

scoring = ScoringWeights(custom_weights)
```

#### Adição de Novos Componentes

Para incluir novas dimensões de análise:

```python
def calculate_new_component(self, df):
    # Implementar lógica do novo componente
    return scores

# Modificar fórmula principal
def calculate_udai_score(self, df):
    # ... cálculo existente ...
    weighted_sum += new_component_score * new_weight
```

#### Integração com Novas Fontes de Dados

```python
def load_new_data_source(self, file_path):
    # Implementar carregamento de nova fonte
    new_data = pd.read_excel(file_path)
    # Integrar com dataset existente
    return integrated_data
```

---

### Solução de Problemas

#### Erros Comuns

**1. Arquivos de Dados Não Encontrados**
```
Error: Municipality data file not found: Carlos.xlsx
```
**Solução:** Verifique se todos os arquivos Excel estão no diretório correto.

**2. Erros de Encoding**
```
UnicodeDecodeError: 'utf-8' codec can't decode
```
**Solução:** Use encoding='latin-1' ou 'cp1252' para arquivos Excel antigos.

**3. Memória Insuficiente**
```
MemoryError: Unable to allocate array
```
**Solução:** Processe dados em chunks ou use máquina com mais RAM.

#### Depuração

**Ativar Logging Detalhado:**
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

**Verificar Dados Intermediários:**
```python
# Inspecionar dataset integrado
integrated_data = scorer.data_processor.get_integrated_data()
print(integrated_data.head())
print(integrated_data.info())
```

**Validar Pontuações:**
```python
# Verificar faixas de pontuação
print(f"UDAI min: {results['udai_score'].min()}")
print(f"UDAI max: {results['udai_score'].max()}")
print(f"UDAI mean: {results['udai_score'].mean()}")
```

---

### Performance e Otimização

#### Tempo de Execução

- **Carregamento de Dados:** ~2-3 segundos
- **Cálculo de Pontuações:** ~1-2 segundos
- **Geração de Resultados:** ~1 segundo
- **Total:** ~5-6 segundos

#### Otimizações Implementadas

1. **Processamento Vetorial:** Uso de NumPy para cálculos eficientes
2. **Cache de Dados:** Evita recarregamento desnecessário
3. **Paralelização:** Processamento independente de componentes
4. **Memória Eficiente:** Uso de tipos de dados otimizados

#### Escalabilidade

O sistema pode processar:
- Até 10.000 municípios sem modificações
- Dados históricos (séries temporais)
- Múltiplos estados simultaneamente

---

### API e Integração

#### Estrutura de Resultados

```python
{
    "municipality_id": int,
    "municipality": str,
    "udai_score": float,
    "udai_rank": int,
    "udai_percentile": float,
    "accessibility_category": str,
    "rail_score": float,
    "bus_score": float,
    "special_transport_score": float,
    "infrastructure_score": float,
    "confidence_score": float,
    "metadata": {
        "has_rail_transport": bool,
        "is_metropolitan": bool,
        "is_coastal": bool,
        "population_density_factor": float,
        "demographic_adjustment": float,
        "geographic_factor": float
    }
}
```

#### Integração com Sistemas Externos

**1. Sistemas GIS:**
```python
# Exportar para formato GIS
results.to_file('udai_results.geojson', driver='GeoJSON')
```

**2. Bancos de Dados:**
```python
# Salvar em PostgreSQL
results.to_sql('udai_scores', engine, if_exists='replace')
```

**3. APIs REST:**
```python
# Criar endpoint FastAPI
@app.get("/udai/{municipality_id}")
def get_udai_score(municipality_id: int):
    return results[results['municipality_id'] == municipality_id].to_dict('records')[0]
```

---

### Contribuição e Manutenção

#### Padrões de Código

- **PEP 8:** Seguir padrões de estilo Python
- **Type Hints:** Incluir anotações de tipo
- **Docstrings:** Documentar todas as funções
- **Testes Unitários:** Cobertura mínima de 80%

#### Versionamento

- **SemVer:** Versionamento semântico (ex: 1.0.0)
- **Changelog:** Registrar todas as mudanças
- **Tags:** Marcar versões estáveis

#### Controle de Qualidade

```bash
# Executar testes
python -m pytest tests/

# Verificar qualidade
flake8 *.py
black *.py
mypy *.py
```

---

### Licença e Citação

#### Licença

Este projeto está licenciado sob os termos da Licença MIT.

#### Citação

Para citar este trabalho:

```
Equipe de Desenvolvimento UDAI. (2025). 
Índice de Acessibilidade ao Deslocamento Urbano (UDAI) - São Paulo.
Versão 1.0. São Paulo: [Instituição].
```

#### Agradecimentos

- Secretaria de Transportes do Estado de São Paulo
- Fundação Seade
- CPTM - Companhia Paulista de Trens Metropolitanos
- Metrô de São Paulo
