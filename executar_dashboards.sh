#!/bin/bash

# Script para executar todos os dashboards simultaneamente
# Sistema Integrado de Análise de Acessibilidade - São Paulo

echo "🚀 Iniciando Sistema de Dashboards de Acessibilidade..."
echo ""

# Dashboard 1 - Barreiras Urbanas (Porta 8502)
echo "🏗️  Iniciando Dashboard 1 - Barreiras Urbanas (porta 8502)..."
cd /home/mateuslima/PI/Dashboards/dashboard_1_barreiras_urbanas
streamlit run app.py --server.port 8502 --server.headless true > /dev/null 2>&1 &
DASH1_PID=$!

# Aguardar 2 segundos
sleep 2

# Dashboard 2 - Mobilidade/UDAI (Porta 8503)
echo "🚌 Iniciando Dashboard 2 - Mobilidade/UDAI (porta 8503)..."
cd /home/mateuslima/PI/Dashboards/dashboard_2_deslocamento
streamlit run app.py --server.port 8503 --server.headless true > /dev/null 2>&1 &
DASH2_PID=$!

# Aguardar 2 segundos
sleep 2

# Dashboard 3 - Transporte/TASM (Porta 8504)
echo "🚆 Iniciando Dashboard 3 - Transporte/TASM (porta 8504)..."
cd /home/mateuslima/PI/Dashboards/dashboard_3_transporte
streamlit run app.py --server.port 8504 --server.headless true > /dev/null 2>&1 &
DASH3_PID=$!

# Aguardar 2 segundos
sleep 2

# Dashboard 4 - Índice Unificado (Porta 8505)
echo "🎯 Iniciando Dashboard 4 - Índice Unificado ML (porta 8505)..."
cd /home/mateuslima/PI/Dashboards/dashboard_4_indice_unificado
streamlit run app.py --server.port 8505 --server.headless true > /dev/null 2>&1 &
DASH4_PID=$!

# Aguardar 3 segundos para todos carregarem
sleep 3

echo ""
echo "✅ Todos os dashboards foram iniciados com sucesso!"
echo ""
echo "📊 Acesse os dashboards em seu navegador:"
echo "   🏗️  Dashboard 1 - Barreiras:      http://localhost:8502"
echo "   🚌 Dashboard 2 - Mobilidade:     http://localhost:8503"
echo "   🚆 Dashboard 3 - Transporte:     http://localhost:8504"
echo "   🎯 Dashboard 4 - Índice ML:      http://localhost:8505"
echo ""
echo "PIDs dos processos:"
echo "   Dashboard 1: $DASH1_PID"
echo "   Dashboard 2: $DASH2_PID"
echo "   Dashboard 3: $DASH3_PID"
echo "   Dashboard 4: $DASH4_PID"
echo ""
echo "⚠️  Para parar todos os dashboards, execute:"
echo "   kill $DASH1_PID $DASH2_PID $DASH3_PID $DASH4_PID"
echo ""
echo "Ou pressione Ctrl+C para interromper este script (os dashboards continuarão rodando)"
echo ""

# Manter o script rodando
echo "✨ Script finalizado! Os dashboards estão rodando em background."
echo "💡 Dica: Abra cada URL em uma aba diferente do navegador!"