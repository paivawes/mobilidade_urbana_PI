import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Configuração da página
st.set_page_config(
    page_title="Painel de Acessibilidade Arquitetônica",
    page_icon="♿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Função para carregar dados
@st.cache_data
def load_data():
    selos_subprefeitura = pd.read_csv('data/selos_por_subprefeitura.csv')
    total_selos = pd.read_csv('data/total_selos.csv')
    temas_equipamentos = pd.read_csv('data/temas_equipamentos.csv')
    selos_ano = pd.read_csv('data/selos_por_ano.csv')
    tipos_equipamentos = pd.read_csv('data/tipos_equipamentos.csv')
    
    return selos_subprefeitura, total_selos, temas_equipamentos, selos_ano, tipos_equipamentos

# Carregar dados
selos_subprefeitura, total_selos, temas_equipamentos, selos_ano, tipos_equipamentos = load_data()

# Título e descrição
st.title("♿ Painel de Acessibilidade Arquitetônica")
st.markdown("""
**Selo de Acessibilidade Arquitetônica da Secretaria Municipal da Pessoa com Deficiência (SMPED)**

O Selo de Acessibilidade atesta que a edificação é adequada para pessoas com deficiência, conforme o estabelecido no Decreto 45.552/2004. 
Ele é concedido pela Comissão Permanente de Acessibilidade – CPA e emitido pela Secretaria Municipal da Pessoa com Deficiência (SMPED).
""")

# Métricas principais no topo
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Total de Selos Emitidos", total_selos['valor'].iloc[0])
with col2:
    st.metric("Período de Análise", total_selos['total_periodo'].iloc[0])
with col3:
    st.metric("Subprefeituras Atendidas", len(selos_subprefeitura))
with col4:
    st.metric("Média por Subprefeitura", round(total_selos['valor'].iloc[0] / len(selos_subprefeitura), 1))

st.divider()

# Sidebar com filtros e informações
st.sidebar.title("🔍 Filtros e Informações")

# Filtro de faixa de valores
st.sidebar.subheader("Filtro por Quantidade de Selos")
min_selos = st.sidebar.slider(
    "Quantidade mínima de selos:",
    min_value=0,
    max_value=int(selos_subprefeitura['quantidade_selos'].max()),
    value=0
)

max_selos = st.sidebar.slider(
    "Quantidade máxima de selos:",
    min_value=0,
    max_value=int(selos_subprefeitura['quantidade_selos'].max()),
    value=int(selos_subprefeitura['quantidade_selos'].max())
)

# Aplicar filtros
dados_filtrados = selos_subprefeitura[
    (selos_subprefeitura['quantidade_selos'] >= min_selos) &
    (selos_subprefeitura['quantidade_selos'] <= max_selos)
]

# Informações adicionais na sidebar
st.sidebar.markdown("---")
st.sidebar.subheader("📊 Estatísticas")
st.sidebar.write(f"**Subprefeitura com mais selos:** {selos_subprefeitura.loc[selos_subprefeitura['quantidade_selos'].idxmax(), 'subprefeitura']}")
st.sidebar.write(f"**Quantidade máxima:** {selos_subprefeitura['quantidade_selos'].max()} selos")
st.sidebar.write(f"**Subprefeitura com menos selos:** {selos_subprefeitura.loc[selos_subprefeitura['quantidade_selos'].idxmin(), 'subprefeitura']}")
st.sidebar.write(f"**Quantidade mínima:** {selos_subprefeitura['quantidade_selos'].min()} selos")

# Abas para diferentes visualizações
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📍 Selos por Subprefeitura", 
    "📈 Evolução Temporal", 
    "🏢 Temas de Equipamentos", 
    "🏛️ Tipos de Equipamentos",
    "📋 Dados Completos"
])

with tab1:
    st.header("Número de Selos de Acessibilidade Arquitetônica por Subprefeitura")
    
    # Gráfico de barras interativo
    fig_barras = px.bar(
        dados_filtrados.sort_values('quantidade_selos', ascending=True),
        x='quantidade_selos',
        y='subprefeitura',
        orientation='h',
        title=f"Selos por Subprefeitura ({len(dados_filtrados)} subprefeituras)",
        labels={
            'quantidade_selos': 'Quantidade de Selos',
            'subprefeitura': 'Subprefeitura'
        },
        color='quantidade_selos',
        color_continuous_scale='Viridis'
    )
    
    fig_barras.update_layout(
        height=600,
        xaxis_title="Quantidade de Selos",
        yaxis_title="Subprefeitura"
    )
    
    st.plotly_chart(fig_barras, use_container_width=True)
    
    # Tabela de dados
    st.subheader("Tabela Detalhada")
    dados_ordenados = dados_filtrados.sort_values('quantidade_selos', ascending=False)
    st.dataframe(
        dados_ordenados,
        column_config={
            "subprefeitura": st.column_config.TextColumn("Subprefeitura", width="large"),
            "quantidade_selos": st.column_config.NumberColumn("Quantidade de Selos", format="%d")
        },
        hide_index=True
    )

with tab2:
    st.header("Selos de Acessibilidade Arquitetônica Concedidos por Ano")
    
    # Gráfico de barras horizontais
    fig_temporal = px.bar(
        selos_ano,
        x='quantidade_selos',
        y='ano',
        orientation='h',
        title="Evolução Anual dos Selos Concedidos",
        labels={
            'quantidade_selos': 'Quantidade de Selos',
            'ano': 'Ano'
        },
        color='quantidade_selos',
        color_continuous_scale='Blues'
    )
    
    fig_temporal.update_layout(
        height=500,
        xaxis_title="Quantidade de Selos",
        yaxis_title="Ano"
    )
    
    st.plotly_chart(fig_temporal, use_container_width=True)
    
    # Estatísticas temporais
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Períodos de Destaque")
        ano_max = selos_ano.loc[selos_ano['quantidade_selos'].idxmax(), 'ano']
        st.write(f"**Ano com mais selos:** {ano_max} ({selos_ano['quantidade_selos'].max()} selos)")
        
        anos_com_selos = len(selos_ano[selos_ano['quantidade_selos'] > 0])
        st.write(f"**Anos com concessões:** {anos_com_selos} de {len(selos_ano)} anos analisados")
    
    with col2:
        st.subheader("Estatísticas")
        media_anual = selos_ano['quantidade_selos'].mean()
        st.write(f"**Média anual:** {media_anual:.1f} selos")
        
        total_periodo = selos_ano['quantidade_selos'].sum()
        st.write(f"**Total no período:** {total_periodo} selos")

with tab3:
    st.header("Temas dos Equipamentos Públicos")
    
    # Gráfico de pizza
    fig_pizza_temas = px.pie(
        temas_equipamentos,
        values='quantidade_selos',
        names='setor',
        title='Distribuição dos Selos por Setor de Equipamentos Públicos',
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    
    fig_pizza_temas.update_traces(
        textposition='inside',
        textinfo='percent+label',
        texttemplate='%{label}<br>%{percent}<br>%{value} selos'
    )
    
    st.plotly_chart(fig_pizza_temas, use_container_width=True)
    
    # Tabela de temas
    st.subheader("Detalhamento por Setor")
    st.dataframe(
        temas_equipamentos.sort_values('quantidade_selos', ascending=False),
        column_config={
            "setor": st.column_config.TextColumn("Setor"),
            "quantidade_selos": st.column_config.NumberColumn("Quantidade de Selos", format="%d"),
            "percentual": st.column_config.NumberColumn("Percentual", format="%d%%")
        },
        hide_index=True
    )

with tab4:
    st.header("Tipos de Equipamentos com Selo de Acessibilidade")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Gráfico de pizza para tipos de equipamentos
        fig_pizza_tipos = px.pie(
            tipos_equipamentos,
            values='quantidade_selos',
            names='tipo_equipamento',
            title='Distribuição: Público vs Privado',
            color_discrete_sequence=['#FF6B6B', '#4ECDC4']
        )
        
        fig_pizza_tipos.update_traces(
            textposition='inside',
            textinfo='percent+label',
            texttemplate='%{label}<br>%{percent}<br>%{value} selos'
        )
        
        st.plotly_chart(fig_pizza_tipos, use_container_width=True)
    
    with col2:
        # Gráfico de barras comparativo
        fig_comparativo = px.bar(
            tipos_equipamentos,
            x='tipo_equipamento',
            y='quantidade_selos',
            title='Comparação: Público vs Privado',
            labels={
                'quantidade_selos': 'Quantidade de Selos',
                'tipo_equipamento': 'Tipo de Equipamento'
            },
            color='tipo_equipamento',
            color_discrete_map={
                'Equipamentos públicos': '#FF6B6B',
                'Setor privado': '#4ECDC4'
            }
        )
        
        fig_comparativo.update_layout(showlegend=False)
        st.plotly_chart(fig_comparativo, use_container_width=True)
    
    # Estatísticas
    st.subheader("Análise Comparativa")
    total_tipos = tipos_equipamentos['quantidade_selos'].sum()
    publico_percent = tipos_equipamentos[tipos_equipamentos['tipo_equipamento'] == 'Equipamentos públicos']['percentual'].iloc[0]
    privado_percent = tipos_equipamentos[tipos_equipamentos['tipo_equipamento'] == 'Setor privado']['percentual'].iloc[0]
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Equipamentos Públicos", f"{tipos_equipamentos[tipos_equipamentos['tipo_equipamento'] == 'Equipamentos públicos']['quantidade_selos'].iloc[0]} selos", f"{publico_percent}%")
    with col2:
        st.metric("Setor Privado", f"{tipos_equipamentos[tipos_equipamentos['tipo_equipamento'] == 'Setor privado']['quantidade_selos'].iloc[0]} selos", f"{privado_percent}%")
    with col3:
        st.metric("Total Geral", f"{total_tipos} selos")

with tab5:
    st.header("📋 Dados Completos")
    
    st.subheader("Todos os Dados Consolidados")
    
    # Exibir todos os dataframes
    st.write("**1. Selos por Subprefeitura**")
    st.dataframe(selos_subprefeitura)
    
    st.write("**2. Total de Selos Emitidos**")
    st.dataframe(total_selos)
    
    st.write("**3. Temas de Equipamentos Públicos**")
    st.dataframe(temas_equipamentos)
    
    st.write("**4. Selos Concedidos por Ano**")
    st.dataframe(selos_ano)
    
    st.write("**5. Tipos de Equipamentos**")
    st.dataframe(tipos_equipamentos)

# Rodapé
st.divider()
st.markdown("""
**Fonte:** Secretaria Municipal da Pessoa com Deficiência (SMPED)  
**Período de análise:** 2003-2024  
**Dados atualizados:** 2024

*Selo de Acessibilidade Arquitetônica - Decreto 45.552/2004*
""")
