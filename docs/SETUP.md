# 🛠️ Setup — Instalação e Configuração

Guia completo para instalar e configurar as ferramentas necessárias.

---

## 🖥️ Requisitos de Sistema

### Mínimo
- CPU: i5/Ryzen 5
- RAM: 8GB
- Disco: 20GB livres
- Python 3.8+

### Recomendado  
- GPU: NVIDIA (CUDA 11.8+)
- RAM: 16GB+
- Disco: 50GB+

---

## 1️⃣ Instalação Base

### Linux/WSL2

```bash
# Atualizar sistema
sudo apt update && sudo apt upgrade -y

# Instalar dependências
sudo apt install -y \
  python3-dev \
  python3-pip \
  ffmpeg \
  libsndfile1 \
  git

# Criar ambiente virtual
python3 -m venv lia_env
source lia_env/bin/activate
```

### macOS

```bash
# Instalar Homebrew (se não tiver)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Intalar dependências
brew install python ffmpeg libsndfile

# Ambiente virtual
python3 -m venv lia_env
source lia_env/bin/activate
```

### Windows

```powershell
# Instalar Python (https://www.python.org)
# Instalar FFmpeg (https://ffmpeg.org/download.html)

# Ambiente virtual
python -m venv lia_env
.\lia_env\Scripts\activate
```

---

## 2️⃣ Ferramentas Recomendadas

### Opção 1: GPT-SoVITS (MELHOR para Emoção)

**Por que escolher:**
- ✅ Preserva emoção melhor
- ✅ Qualidade natural
- ✅ Menos robótico
- ⚠️ Mais lenta

```bash
git clone https://github.com/RVC-Boss/GPT-SoVITS.git
cd GPT-SoVITS
pip install -r requirements.txt

# Baixar modelo
python prepare_models.py
```

**Uso básico:**
```bash
python inference_main.py \
  --text "seu texto em português" \
  --text_lang pt \
  --ref_audio voice_sample.wav \
  --output output.wav
```

---

### Opção 2: OpenVoice (VERSÁTIL)

**Por que escolher:**
- ✅ Rápido
- ✅ Preserva tom
- ✅ Fácil de usar
- ⚠️ Menos customizável

```bash
pip install openvoice

# Ou compilar do source
git clone https://github.com/myshell-ai/OpenVoice.git
cd OpenVoice
pip install -e .
```

**Uso básico:**
```python
from openvoice import se_extractor, tts_engine

# Extrair características de voz
speaker_emb = se_extractor.get_speaker_embedding("voice_sample.wav")

# Gerar áudio
tts_engine.tts("seu texto", speaker_emb, "output.wav")
```

---

### Opção 3: RVC (Real Voice Clone)

**Por que escolher:**
- ✅ Muito customizável
- ✅ Comunidade grande
- ✅ WebUI fácil
- ⚠️ Requer mais GPU

```bash
git clone https://github.com/RVC-Project/Retrieval-based-Voice-Conversion.git
cd Retrieval-based-Voice-Conversion

# Para GUI
python infer-web.py

# Ou CLI
pip install -r requirements.txt
```

---

## 3️⃣ Dependências Python

```bash
# Core
pip install librosa soundfile scipy numpy

# Processamento de vídeo
pip install opencv-python moviepy ffmpeg-python

# TTS/Voice
pip install torch torchaudio  # Para GPU: torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Utilidades
pip install pydub matplotlib tqdm pyyaml
```

---

## 4️⃣ Setup de GPU (Opcional mas Recomendado)

### NVIDIA CUDA

```bash
# Verificar NVIDIA
nvidia-smi

# Instalar CUDA Toolkit
# Acesse: https://developer.nvidia.com/cuda-toolkit-archive

# Para Linux (exemplo CUDA 11.8):
wget https://developer.download.nvidia.com/compute/cuda/11.8.0/local_installers/cuda_11.8.0_520.61.05_linux.run
sudo sh cuda_11.8.0_520.61.05_linux.run
```

### PyTorch com CUDA

```bash
# Desinstalar versão CPU
pip uninstall torch torchaudio torchvision

# Instalar com CUDA 11.8
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Verificar
python -c "import torch; print(torch.cuda.is_available())"
```

---

## 5️⃣ Verificar Instalação

```bash
# Testar Python
python --version

# Testar FFmpeg
ffmpeg -version

# Testar bibliotecas
python -c "import librosa, scipy, numpy, torch; print('✅ Tudo OK!')"

# Testar GPU (se aplicável)
python -c "import torch; print('GPU disponível:' if torch.cuda.is_available() else 'CPU mode')"
```

---

## 6️⃣ Configurar Ambiente

```bash
# No diretório Lia, criar .env
cat > .env << EOF
# Ferramentas
TTS_ENGINE=gptsovits  # ou openvoice, rvc
DEVICE=cuda  # ou cpu
MODEL_PATH=./models/
OUTPUT_PATH=./projects/

# Opções
PRESERVE_QUALITY=true
EMOTIONAL_MODE=true
EOF
```

---

## 🐛 Troubleshooting Comum

### Erro: "CUDA not found"
```bash
# Verificar instalação CUDA
nvcc --version

# Se não funcionar, usar CPU:
export DEVICE=cpu
```

### Erro: "Out of Memory"
```bash
# Reduzir batch size
export BATCH_SIZE=2

# Ou usar CPU
export DEVICE=cpu
```

### Erro com FFmpeg
```bash
# Reinstalar
pip uninstall ffmpeg-python
pip install ffmpeg-python

# Ou instalar FFmpeg do sistema
sudo apt install ffmpeg  # Linux
brew install ffmpeg     # macOS
```

---

## ✅ Pronto!

Agora vá para [WORKFLOW.md](WORKFLOW.md) para começar a traduzir vídeos.
