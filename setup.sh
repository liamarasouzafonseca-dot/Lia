#!/bin/bash
#
# setup.sh - Script de setup rápido para Lia
#
# Uso: bash setup.sh
#

set -e

echo "=========================================="
echo "🎤 Lia Project Setup"
echo "=========================================="
echo ""

# 1. Verificar Python
echo "1️⃣ Verificando Python..."
python3 --version

# 2. Criar ambiente virtual
echo ""
echo "2️⃣ Criando ambiente virtual..."
if [ ! -d "lia_env" ]; then
    python3 -m venv lia_env
    echo "✅ Ambiente criado"
else
    echo "✅ Ambiente já existe"
fi

# 3. Ativar ambiente
echo ""
echo "3️⃣ Ativando ambiente..."
source lia_env/bin/activate

# 4. Instalar dependências
echo ""
echo "4️⃣ Instalando dependências..."
pip install --upgrade pip
pip install -r requirements.txt

# 5. Verificar FFmpeg
echo ""
echo "5️⃣ Verificando FFmpeg..."
if command -v ffmpeg &> /dev/null; then
    echo "✅ FFmpeg encontrado"
    ffmpeg -version | head -n 1
else
    echo "⚠️ FFmpeg não encontrado. Instale com:"
    echo "   sudo apt install ffmpeg (Linux)"
    echo "   brew install ffmpeg (macOS)"
fi

# 6. Dar permissão aos scripts
echo ""
echo "6️⃣ Configurando scripts..."
chmod +x scripts/*.py

# 7. Criar estrutura de pastas
echo ""
echo "7️⃣ Criando estrutura..."
mkdir -p projects/{example}/{{input,output,temp},docs,prompts,config}

# 8. Informações finais
echo ""
echo "=========================================="
echo "✅ Setup Completo!"
echo "=========================================="
echo ""
echo "Próximos passos:"
echo "1. Ativar ambiente: source lia_env/bin/activate"
echo "2. Ver documentação: cat docs/WORKFLOW.md"
echo "3. Criar projeto: mkdir -p projects/seu_projeto/{input,output,temp}"
echo "4. Ler guias: docs/SETUP.md, docs/TOOLS_COMPARISON.md"
echo ""
echo "Obrigado por usar Lia! 🎵"
echo ""
