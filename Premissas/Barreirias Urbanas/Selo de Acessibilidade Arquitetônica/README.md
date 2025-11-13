# Painel de Acessibilidade Arquitetônica

Painel interativo desenvolvido em Streamlit para visualização dos dados do Selo de Acessibilidade Arquitetônica da Secretaria Municipal da Pessoa com Deficiência (SMPED) de São Paulo.

## 📋 Sobre o Projeto

Este painel apresenta dados sobre os selos de acessibilidade arquitetônica concedidos entre 2003 e 2024, mostrando a distribuição geográfica por subprefeituras, evolução temporal, tipos de equipamentos e temas dos setores atendidos.

## 🎯 Funcionalidades

### Visualizações Principais
- **📍 Selos por Subprefeitura**: Gráfico de barras interativo com filtros de quantidade
- **📈 Evolução Temporal**: Análise anual das concessões de selos
- **🏢 Temas de Equipamentos**: Distribuição por setores (Educação, Transportes, Saúde, etc.)
- **🏛️ Tipos de Equipamentos**: Comparação entre setor público e privado
- **📋 Dados Completos**: Tabelas com todos os dados consolidados

### Recursos Interativos
- Filtros dinâmicos por faixa de quantidade de selos
- Gráficos interativos com zoom e hover
- Tabelas ordenáveis
- Métricas em tempo real
- Layout responsivo

## 🛠️ Tecnologias Utilizadas

- **Streamlit**: Framework para aplicações web interativas
- **Pandas**: Manipulação e análise de dados
- **Plotly**: Visualizações interativas
- **Python**: Linguagem principal

## 📁 Estrutura do Projeto

```
├── app.py                    # Aplicação principal Streamlit
├── requirements.txt          # Dependências do projeto
├── README.md                # Documentação
└── data/                    # Pasta com os dados
    ├── selos_por_subprefeitura.csv
    ├── total_selos.csv
    ├── temas_equipamentos.csv
    ├── selos_por_ano.csv
    └── tipos_equipamentos.csv
```

## 🚀 Como Executar

### Pré-requisitos
- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Instalação

1. **Clone o repositório** (se aplicável) ou navegue até a pasta do projeto:
```bash
cd "Premissa_Barreirias Urbanas/Selo de Acessibilidade Arquitetônica"
```

2. **Instale as dependências**:
```bash
pip install -r requirements.txt
```

3. **Execute a aplicação**:
```bash
streamlit run app.py
```

4. **Acesse o painel**:
Abra seu navegador e acesse `http://localhost:8501`

## 📊 Fonte dos Dados

- **Órgão**: Secretaria Municipal da Pessoa com Deficiência (SMPED)
- **Período**: 2003-2024
- **Total de Selos**: 484
- **Base Legal**: Decreto 45.552/2004

## 🎨 Visualizações Disponíveis

### 1. Selos por Subprefeitura
- Gráfico de barras horizontais colorido
- Filtros por quantidade mínima e máxima
- Tabela detalhada com ordenação
- Destaque para Campo Limpo (23 selos) e Butantã (13 selos)

### 2. Evolução Temporal
- Gráfico de barras horizontais por ano
- Estatísticas de períodos de destaque
- Análise de média anual e totais
- Destaque para 2003 (78 selos) e 2019 (51 selos)

### 3. Temas de Equipamentos Públicos
- Gráfico de pizza interativo
- Educação lidera com 74% (190 selos)
- Transportes e Prédios públicos: 7% cada
- Parques e Saúde: 6% cada

### 4. Tipos de Equipamentos
- Comparação público vs privado
- Equipamentos públicos: 52% (254 selos)
- Setor privado: 48% (230 selos)
- Visualizações duplas (pizza e barras)

## 🔧 Personalização

### Modificando Cores e Estilos
Os gráficos utilizam escalas de cores do Plotly que podem ser personalizadas no arquivo `app.py`:

```python
# Exemplo de modificação de cores
color_continuous_scale='Viridis'  # Pode ser 'Blues', 'Reds', 'Greens', etc.
color_discrete_sequence=['#FF6B6B', '#4ECDC4']  # Cores personalizadas
```

### Adicionando Novos Filtros
Novos filtros podem ser adicionados na sidebar:

```python
# Exemplo de novo filtro
filtro_regiao = st.sidebar.selectbox(
    "Região:",
    ["Todas", "Norte", "Sul", "Leste", "Oeste", "Centro"]
)
```

## 📱 Compatibilidade

- **Navegadores**: Chrome, Firefox, Safari, Edge
- **Dispositivos**: Desktop, Tablet, Mobile (responsivo)
- **Sistemas**: Windows, macOS, Linux

## 🐛 Troubleshooting

### Problemas Comuns

1. **Erro de módulo não encontrado**:
```bash
pip install -r requirements.txt
```

2. **Porta 8501 já em uso**:
```bash
streamlit run app.py --server.port 8502
```

3. **Dados não carregando**:
- Verifique se a pasta `data/` existe
- Confirme se todos os arquivos CSV estão presentes

## 📞 Suporte

Caso encontre algum problema ou tenha sugestões de melhorias, por favor, abra uma issue no repositório do projeto.

## 📄 Licença

Este projeto é para fins demonstrativos e educacionais, utilizando dados públicos da Prefeitura de São Paulo.

---

**Desenvolvido com Python + Streamlit + Plotly**
