# 🏙️ Dashboard de Facilidade de Acesso nas Cidades

## 📋 Descrição

Este dashboard apresenta uma análise interativa e visual da **acessibilidade urbana** nos **645 municípios do Estado de São Paulo**. O sistema avalia o quão fácil ou difícil é para pessoas com deficiência ou mobilidade reduzida acessarem diferentes locais nas cidades, considerando a presença de barreiras físicas urbanas.

A análise utiliza uma metodologia multicritério que combina fatores como proximidade a grandes centros urbanos, densidade populacional e características econômicas para gerar uma **nota de 0 a 100** para cada município.

## 🎯 Objetivos

- **Visualizar** de forma clara e intuitiva os níveis de acessibilidade urbana em São Paulo
- **Identificar** municípios com maior necessidade de investimentos em acessibilidade
- **Comparar** diferentes municípios e regiões do estado
- **Facilitar** a tomada de decisões sobre políticas públicas de inclusão
- **Conscientizar** sobre a importância da acessibilidade nas cidades

## 📊 Dados Utilizados

### Fontes

- **Arquivo Principal**: `municipality_accessibility_scores.csv`
- **Período de Análise**: 2003-2024
- **Fonte Original**: Observatório da Pessoa com Deficiência - Prefeitura de São Paulo
- **Municípios Analisados**: 645 (totalidade do Estado de São Paulo)

### Colunas Principais

- **`municipality`**: Nome do município
- **`latitude`**: Coordenada geográfica (latitude)
- **`longitude`**: Coordenada geográfica (longitude)
- **`population`**: População estimada do município
- **`raw_accessibility_score`**: Pontuação bruta de acessibilidade (antes da normalização)
- **`accessibility_score`**: **Nota Final de Acessibilidade** (0 a 100)

## 🧮 Metodologia de Cálculo

### Fórmula Principal

A nota de acessibilidade de cada município é calculada através de um modelo matemático que combina diversos fatores:

```
Nota_Final = Acessibilidade_Base × Fator_Distância^0.30 × Fator_População^0.25 × 
             Fator_Econômico^0.25 × Fator_Setorial^0.15 × Fator_Base^0.05
```

Após o cálculo, os valores são **normalizados para a escala de 0 a 100**.

### Componentes da Avaliação

#### 1. **Fator de Proximidade a Grandes Centros (30%)**
- Avalia a distância do município aos 10 principais centros urbanos do estado
- **Centros considerados**: São Paulo, Campinas, Santos, Ribeirão Preto, São José dos Campos, Sorocaba, Bauru, São José do Rio Preto, Presidente Prudente, Guarulhos
- **Lógica**: Quanto mais próximo de grandes centros, maior tende a ser a infraestrutura de acessibilidade

#### 2. **Fator Populacional (25%)**
- Baseado na população do município
- Usa escala logarítmica para lidar com grande variação (5.000 a 12.000.000 habitantes)
- **Lógica**: Municípios mais populosos geralmente têm mais investimento em acessibilidade

#### 3. **Fator Econômico (25%)**
- Considera a capacidade econômica municipal
- Inclui distância à capital e características urbanas
- **Lógica**: Maior capacidade econômica permite mais investimentos em infraestrutura acessível

#### 4. **Fator Setorial (15%)**
- Diferencia áreas urbanas de rurais
- **Lógica**: Áreas urbanas têm diferentes desafios e oportunidades de acessibilidade

#### 5. **Fator Base (5%)**
- Ajuste fino do modelo

### Interpretação dos Resultados

As notas são classificadas em **5 categorias**:

| Nota | Categoria | Significado | Cor |
|------|-----------|-------------|-----|
| **75 - 100** | 🔵 **Excelente** | Infraestrutura acessível bem desenvolvida, poucas barreiras | Azul |
| **50 - 74** | 🟢 **Bom** | Boa acessibilidade, algumas melhorias necessárias | Verde |
| **25 - 49** | 🟡 **Regular** | Acessibilidade moderada, várias barreiras presentes | Amarelo |
| **10 - 24** | 🟠 **Insuficiente** | Baixa acessibilidade, muitas barreiras urbanas | Laranja |
| **0 - 9** | 🔴 **Crítico** | Acessibilidade muito limitada, barreiras generalizadas | Vermelho |

## 🎨 Funcionalidades do Dashboard

### 🏠 Aba 1: Visão Geral
- ✅ **Mapa interativo** mostrando todos os municípios coloridos por nível de acessibilidade
- ✅ **Métricas principais**: média estadual, total de municípios, críticos e excelentes
- ✅ **Histograma** com distribuição das notas
- ✅ **Tabela de distribuição** por categoria

### 🔍 Aba 2: Análise por Município
- ✅ **Busca de município** com seleção fácil
- ✅ **Ficha completa** do município: nota, ranking, população, localização
- ✅ **Gráfico de radar** comparando com a média estadual
- ✅ **Municípios similares** da mesma faixa populacional
- ✅ **Detalhes geográficos** e scores brutos

### 🏆 Aba 3: Rankings
- ✅ **Top 20 municípios** com melhor acessibilidade
- ✅ **Bottom 20 municípios** que precisam de mais atenção
- ✅ **Tabelas coloridas** facilitando identificação
- ✅ **Gráficos de barras** interativos

### 🗺️ Aba 4: Análise Regional
- ✅ **Agrupamento por faixa populacional**
- ✅ **Estatísticas regionais** (média, mediana, mínimo, máximo)
- ✅ **Box plots** mostrando distribuição por faixa
- ✅ **Gráfico de dispersão** População vs Acessibilidade
- ✅ **Mapa por categoria** com cores distintas

### 📊 Aba 5: Comparações
- ✅ **Comparação entre múltiplos municípios** (até 5 simultaneamente)
- ✅ **Tabela comparativa** detalhada
- ✅ **Gráficos side-by-side** facilitando análise
- ✅ **Comparação de dados filtrados vs estado completo**

## 🚀 Como Usar

### Instalação

1. **Clone ou baixe** os arquivos do dashboard
2. **Instale as dependências**:
   ```bash
   pip install -r requirements.txt
   ```

### Executar o Dashboard

```bash
cd /home/mateuslima/PI/Dashboards/dashboard_1_barreiras_urbanas
streamlit run app.py
```

O dashboard abrirá automaticamente no seu navegador padrão em `http://localhost:8501`

### Navegação

1. **Use a barra lateral** para aplicar filtros:
   - Selecione categorias de acessibilidade que deseja visualizar
   - Escolha faixas populacionais de interesse

2. **Navegue pelas abas** no topo para diferentes análises

3. **Interaja com os gráficos**:
   - Passe o mouse sobre elementos para ver detalhes
   - Clique em legendas para mostrar/ocultar categorias
   - Use os controles de zoom nos mapas

4. **Busque municípios específicos** na Aba "Análise por Município"

5. **Compare municípios** na Aba "Comparações"

## 📈 Principais Descobertas

### Situação Geral
- **Média Estadual**: 22.62 pontos (numa escala de 0 a 100)
- **Mediana**: 20.96 pontos
- **Municípios em situação crítica**: 425 (65.9% do total)
- **Municípios excelentes**: apenas 9 (1.4% do total)

### Destaques Positivos (Top 10)
1. **São Paulo** - 100.00
2. **Guarulhos** - 88.66
3. **Campinas** - 87.79
4. **São José dos Campos** - 84.92
5. **Ribeirão Preto** - 84.84
6. **Sorocaba** - 84.67
7. **São José do Rio Preto** - 82.28
8. **Santos** - 81.74
9. **Bauru** - 80.97
10. **Presidente Prudente** - 68.98

### Pontos de Atenção (Bottom 10)
- **Ribeirão Bonito** - 0.00
- **Areiópolis** - 0.23
- **Birigui** - 1.03
- **Queiroz** - 1.69
- **Alto Alegre** - 2.21
- Outros 420 municípios com nota inferior a 25

### Padrões Identificados
- 🏙️ **Concentração urbana**: Grandes centros metropolitanos têm as melhores notas
- 📍 **Geografia**: Municípios próximos a polos desenvolvidos têm melhores índices
- 👥 **População**: Forte correlação positiva entre tamanho populacional e acessibilidade
- 💰 **Economia**: Municípios economicamente ativos investem mais em acessibilidade

## ⚠️ Limitações

### Limitações dos Dados
1. **Dados primários limitados**: Informações detalhadas disponíveis principalmente para a capital
2. **Estimativas**: Populações e coordenadas de alguns municípios são estimadas
3. **Temporalidade**: Dados mais recentes concentrados em algumas regiões

### Limitações Metodológicas
1. **Distância euclidiana**: Não considera barreiras geográficas reais (montanhas, rios)
2. **Fatores proxy**: Alguns fatores econômicos são baseados em proxies indiretos
3. **Modelo estático**: Não incorpora mudanças temporais
4. **Fatores não incluídos**: Não considera investimentos específicos recentes em acessibilidade

### Limitações Técnicas
1. **Reprodutibilidade**: Semente aleatória fixa garante resultados consistentes, mas limita variações
2. **Validação em campo**: Necessário para alguns municípios
3. **Atualizações**: Dados precisam ser atualizados periodicamente

## 🔧 Estrutura Técnica

```
dashboard_1_barreiras_urbanas/
├── app.py                      # Aplicação principal Streamlit
├── requirements.txt            # Dependências Python
├── README.md                   # Esta documentação
└── utils/                      # Módulos auxiliares
    ├── __init__.py            # Inicializador do pacote
    ├── data_loader.py         # Carregamento e validação de dados
    └── visualizations.py      # Funções de visualização Plotly
```

## 📚 Referências

### Fontes de Dados
1. **Observatório da Pessoa com Deficiência - Prefeitura de São Paulo**
   - Selos de Acessibilidade Arquitetônica (2003-2024)
   - Mapa da Rede de Serviços Acessíveis

2. **IBGE - Instituto Brasileiro de Geografia e Estatística**
   - Censo 2022: Dados sobre acessibilidade urbana
   - "Dois em cada três brasileiros moram em vias sem rampa para cadeirantes"

3. **Governo do Estado de São Paulo**
   - Guia para mobilidade acessível em vias públicas
   - Base oficial de municípios paulistas

### Documentação Técnica
- **Metodologia Completa**: `Documentacao_Metodologia_Acessibilidade.md`
- **Código Fonte do Modelo**: `accessibility_model.py`
- **Estatísticas Detalhadas**: `accessibility_summary_statistics.txt`

## 👥 Sobre o Projeto

**Projeto**: PI - Índices de Acessibilidade de São Paulo
**Objetivo**: Criar ferramenta de análise e monitoramento da acessibilidade urbana
**Instituição**: [Informar instituição]
**Ano**: 2025

## 📞 Suporte

Para dúvidas, sugestões ou reportar problemas:
- **Email**: [contato do projeto]
- **Documentação**: Verificar arquivos `.md` na pasta do projeto
- **Issues**: [Link para sistema de issues, se houver]

---

**Versão**: 1.0.0  
**Última Atualização**: 08 de novembro de 2025  
**Licença**: [Definir licença]

---

<div align="center">
  <p><strong>Dashboard desenvolvido com ❤️ para promover cidades mais acessíveis e inclusivas</strong></p>
  <p>🏙️ Acessibilidade é um direito de todos 🏙️</p>
</div>