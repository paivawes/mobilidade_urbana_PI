"""
Dashboard Principal - Sistema Integrado de Análise de Acessibilidade
Sistema Completo de Análise de Acessibilidade dos Municípios de São Paulo

Navegue entre os dashboards usando os links abaixo!
"""

import streamlit as st
import subprocess
import socket
from pathlib import Path

# ==================== CONFIGURAÇÃO ====================
st.set_page_config(
    page_title="Sistema de Acessibilidade - SP",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== ESTILOS GLOBAIS ====================
st.markdown("""
    <style>
    .main { padding: 0rem 1rem; }
    .stMetric {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
    }
    h1 {
        color: #1f77b4;
        padding-bottom: 10px;
        border-bottom: 3px solid #1f77b4;
    }
    .dashboard-card {
        padding: 20px;
        border-radius: 10px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        margin: 10px 0;
    }
    .dashboard-card h3 {
        color: white;
        margin: 0;
    }
    .info-box {
        background-color: #f8f9fa;
        padding: 20px;
        border-radius: 10px;
        border-left: 4px solid #1f77b4;
        margin: 10px 0;
    }
    .command-box {
        background-color: #2d2d2d;
        color: #00ff00;
        padding: 15px;
        border-radius: 5px;
        font-family: 'Courier New', monospace;
        margin: 10px 0;
    }
    </style>
""", unsafe_allow_html=True)

# ==================== FUNÇÕES AUXILIARES ====================

def encontrar_porta_disponivel(start=8502):
    """Encontra uma porta disponível para executar o Streamlit"""
    for port in range(start, start + 10):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(('localhost', port)) != 0:
                return port
    return None

# ==================== CONTEÚDO PRINCIPAL ====================

st.title("🏙️ Sistema Integrado de Análise de Acessibilidade")
st.markdown("## Municípios do Estado de São Paulo")

st.markdown("""
Bem-vindo ao **Sistema Integrado de Análise de Acessibilidade**! 
Este sistema analisa a acessibilidade de **645 municípios** do Estado de São Paulo 
através de **três premissas fundamentais**.
""")

st.markdown("---")

# ==================== NAVEGAÇÃO PARA DASHBOARDS ====================

st.header("📍 Acesse os Dashboards")

st.info("""
**Como usar este sistema:**
1. Deixe esta página aberta como referência
2. Abra um novo terminal para cada dashboard que quiser visualizar
3. Execute os comandos abaixo
4. Os dashboards abrirão em diferentes portas do navegador
""")

# Cards dos dashboards com comandos
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="dashboard-card">
        <h3>🏗️ Dashboard 1: Barreiras Urbanas</h3>
        <p><b>Premissa 1 - Infraestrutura Física</b></p>
        <p>Analisa a acessibilidade física dos municípios:</p>
        <ul>
            <li>Calçadas e rampas</li>
            <li>Sinalização tátil</li>
            <li>Infraestrutura urbana</li>
        </ul>
        <p><b>Escala:</b> 0-100 pontos</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="command-box">
    cd /home/mateuslima/PI/Dashboards/dashboard_1_barreiras_urbanas<br>
    streamlit run app.py --server.port 8502
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
    <div class="dashboard-card">
        <h3>🚌 Dashboard 2: Mobilidade/UDAI</h3>
        <p><b>Premissa 2 - Transporte Público</b></p>
        <p>Avalia o acesso ao transporte público:</p>
        <ul>
            <li>Ferrovia (40%)</li>
            <li>Ônibus (35%)</li>
            <li>Transporte Especial (15%)</li>
            <li>Infraestrutura (10%)</li>
        </ul>
        <p><b>Escala:</b> 0-10 pontos</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="command-box">
    cd /home/mateuslima/PI/Dashboards/dashboard_2_deslocamento<br>
    streamlit run app.py --server.port 8503
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="dashboard-card">
        <h3>🚆 Dashboard 3: Transporte/TASM</h3>
        <p><b>Premissa 3 - Qualidade dos Serviços</b></p>
        <p>Mensura a qualidade do transporte:</p>
        <ul>
            <li>Infraestrutura (35%)</li>
            <li>Disponibilidade (30%)</li>
            <li>Investimentos (20%)</li>
            <li>Feedback (15%)</li>
        </ul>
        <p><b>Escala:</b> 0-1 pontos</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="command-box">
    cd /home/mateuslima/PI/Dashboards/dashboard_3_transporte<br>
    streamlit run app.py --server.port 8504
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
    <div class="dashboard-card" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">
        <h3>🎯 Dashboard 4: Índice Unificado</h3>
        <p><b>Integração com Machine Learning</b></p>
        <p>Combina as 3 premissas usando ML:</p>
        <ul>
            <li>PCA (Redução de Dimensionalidade)</li>
            <li>K-Means (Clustering)</li>
            <li>Índice Ponderado (0-100)</li>
        </ul>
        <p><b>Pesos:</b> Barreiras 35% | UDAI 35% | TASM 30%</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="command-box">
    cd /home/mateuslima/PI/Dashboards/dashboard_4_indice_unificado<br>
    streamlit run app.py --server.port 8505
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ==================== LINKS RÁPIDOS ====================

st.header("🔗 Links Rápidos (após executar os comandos acima)")

st.markdown("""
Depois de executar os comandos em terminais separados, acesse cada dashboard:

- 🏗️ **Dashboard 1:** [http://localhost:8502](http://localhost:8502)
- 🚌 **Dashboard 2:** [http://localhost:8503](http://localhost:8503)
- 🚆 **Dashboard 3:** [http://localhost:8504](http://localhost:8504)
- 🎯 **Dashboard 4:** [http://localhost:8505](http://localhost:8505)
""")

st.markdown("---")

# ==================== SCRIPT DE EXECUÇÃO RÁPIDA ====================

st.header("⚡ Script para Executar Todos os Dashboards")

st.markdown("""
Para facilitar, você pode usar este script que abre todos os dashboards de uma vez:
""")

script_bash = """#!/bin/bash

# Script para executar todos os dashboards simultaneamente

echo "🚀 Iniciando Sistema de Dashboards..."

# Dashboard 1 - Barreiras Urbanas
cd /home/mateuslima/PI/Dashboards/dashboard_1_barreiras_urbanas
streamlit run app.py --server.port 8502 &

# Dashboard 2 - Mobilidade/UDAI
cd /home/mateuslima/PI/Dashboards/dashboard_2_deslocamento
streamlit run app.py --server.port 8503 &

# Dashboard 3 - Transporte/TASM
cd /home/mateuslima/PI/Dashboards/dashboard_3_transporte
streamlit run app.py --server.port 8504 &

# Dashboard 4 - Índice Unificado
cd /home/mateuslima/PI/Dashboards/dashboard_4_indice_unificado
streamlit run app.py --server.port 8505 &

echo "✅ Todos os dashboards foram iniciados!"
echo ""
echo "📊 Acesse os dashboards em:"
echo "  - Dashboard 1: http://localhost:8502"
echo "  - Dashboard 2: http://localhost:8503"
echo "  - Dashboard 3: http://localhost:8504"
echo "  - Dashboard 4: http://localhost:8505"
echo ""
echo "⚠️ Para parar todos os dashboards, pressione Ctrl+C"

wait
"""

st.code(script_bash, language='bash')

st.markdown("""
**Para usar o script:**
1. Copie o código acima
2. Salve em um arquivo chamado `executar_dashboards.sh`
3. Dê permissão de execução: `chmod +x executar_dashboards.sh`
4. Execute: `./executar_dashboards.sh`
""")

st.markdown("---")

# ==================== MÉTRICAS ====================

st.subheader("📊 Visão Geral do Sistema")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total de Municípios", "645")
with col2:
    st.metric("Premissas Analisadas", "3")
with col3:
    st.metric("Dashboards", "4")
with col4:
    st.metric("Técnicas ML", "2")

st.markdown("---")

# ==================== INFORMAÇÕES ====================

st.info("""
### 🎯 Sobre o Sistema

**Dashboards Individuais:**
- Cada dashboard roda independentemente
- Vários dashboards podem executar simultaneamente
- Cada um em sua própria porta (8502-8505)

**Vantagens:**
- ✅ Sem conflitos de imports
- ✅ Performance otimizada
- ✅ Dashboards completos com todas as funcionalidades
- ✅ Fácil manutenção

### 📚 Documentação

Cada dash board possui README completo:
- Dashboard 1: `/home/mateuslima/PI/Dashboards/dashboard_1_barreiras_urbanas/README.md`
- Dashboard 2: `/home/mateuslima/PI/Dashboards/dashboard_2_deslocamento/README.md`
- Dashboard 3: `/home/mateuslima/PI/Dashboards/dashboard_3_transporte/README.md`
- Dashboard 4: `/home/mateuslima/PI/Dashboards/dashboard_4_indice_unificado/README.md`
""")

st.success("""
💡 **Dica:** Para melhor experiência, execute todos os 4 dashboards usando o script acima 
e navegue entre eles usando diferentes abas do navegador!
""")

st.markdown("---")

# ==================== INFORMAÇÕES TÉCNICAS ====================

with st.expander("🔧 Informações Técnicas do Sistema"):
    st.markdown("""
    ### Tecnologias Utilizadas
    
    - **Python 3.8+** - Linguagemde programação
    - **Streamlit** - Framework de dashboards
    - **Plotly** - Visualizações interativas
    - **Pandas** - Análise de dados
    - **Scikit-learn** - Machine Learning
    - **NumPy** - Operações numéricas
    
    ### Estrutura dos Dados
    
    **Premissa 1 - Barreiras Urbanas:**
    - Arquivo: `municipality_accessibility_scores.csv`
    - Municípios: 645
    - Escala: 0-100
    
    **Premissa 2 - Mobilidade/UDAI:**
    - Arquivo: `Indice_Acessibilidade_Deslocamento_Final.csv`
    - Municípios: 644
    - Escala: 0-10
    - Componentes: Ferrovia, Ônibus, Transporte Especial, Infraestrutura
    
    **Premissa 3 - Transporte/TASM:**
    - Arquivo: `TASM_Accessibility_Scores.csv`
    - Municípios: 644
    - Escala: 0-1
    - Componentes: Infraestrutura, Serviços, Investimento, Feedback
    - **Limitação:** 2 componentes zerados (55% do peso)
    
    ### Metodologia do Índice Unificado
    
    1. **Normalização:** Conversão para escala 0-100
    2. **Ponderação:** Barreiras 35% + UDAI 35% + TASM 30%
    3. **PCA:** Redução dimensional (3D → 2D)
    4. **K-Means:** Clustering em 5 categorias
    5. **Validação:** Métricas de qualidade
    """)

with st.expander("📖 Guia Rápido de Uso"):
    st.markdown("""
    ### Como Navegar no Sistema
    
    **Opção 1 - Dashboards Separados (RECOMENDADO):**
    1. Abra 4 terminais diferentes
    2. Execute um comando diferente em cada terminal
    3. Navegue entre os dashboards usando abas do navegador
    
    **Opção 2 - Script Automatizado:**
    1. Copie o script bash fornecido acima
    2. Salve como `executar_dashboards.sh`
    3. Execute `./executar_dashboards.sh`
    4. Todos os 4 dashboards abrirão automaticamente
    
    **Opção 3 - Um de Cada Vez:**
    1. Execute um dashboard por vez
    2. Explore completamente
    3. Feche e abra o próximo
    
    ### Recomendação de Ordem
    
    1. **Comece pelo Dashboard 1** (Barreiras Urbanas)
    2. **Depois Dashboard 2** (Mobilidade/UDAI)
    3. **Em seguida Dashboard 3** (Transporte/TASM)
    4. **Finalize com Dashboard 4** (Índice Unificado com ML)
    
    Essa ordem ajuda a entender cada premissa antes de ver a análise integrada!
    """)

st.markdown("---")

# ==================== RODAPÉ ====================

st.markdown("""
<div class="info-box">
    <h4>🏙️ Sistema Integrado de Análise de Acessibilidade - São Paulo</h4>
    <p><b>Total de Código:</b> ~9,813 linhas (dashboards + sistema principal)</p>
    <p><b>Dashboards:</b> 4 completos e funcionais</p>
    <p><b>Machine Learning:</b> PCA + K-Means implementados</p>
    <p><b>Desenvolvido com:</b> Python, Streamlit, Plotly, Pandas, Scikit-learn</p>
    <p><b>Última atualização:</b> Novembro 2025</p>
</div>
""", unsafe_allow_html=True)

# ==================== SIDEBAR ====================

st.sidebar.title("🏙️ Sistema de Acessibilidade")
st.sidebar.markdown("### Dashboard Principal")
st.sidebar.markdown("---")

st.sidebar.info("""
**Navegação:**

Este é o dashboard principal que serve como HUB central do sistema.

Use os comandos fornecidos na página principal para abrir cada dashboard em portas separadas.

**Dashboards Disponíveis:**
- 🏗️ Dashboard 1 (porta 8502)
- 🚌 Dashboard 2 (porta 8503)
- 🚆 Dashboard 3 (porta 8504)
- 🎯 Dashboard 4 (porta 8505)
""")

st.sidebar.success("""
✅ **Status do Sistema:**

Todos os 4 dashboards estão prontos e funcionais!

Execute os comandos para iniciá-los.
""")

st.sidebar.markdown("---")

st.sidebar.markdown("""
**📚 Documentação:**

Consulte os READMEs:
- README Principal
- README Dashboard 1
- README Dashboard 2
- README Dashboard 3
- README Dashboard 4
""")