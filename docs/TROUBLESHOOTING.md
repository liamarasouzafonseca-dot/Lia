# 🐛 Troubleshooting e FAQ

Soluções para problemas comuns ao usar Lia.

---

## 📥 Problemas de Instalação

### FFmpeg não encontrado

**Erro:** `FFmpeg not found` ou `ffmpeg: command not found`

**Solução:**

Linux (Ubuntu/Debian):
```bash
sudo apt update
sudo apt install ffmpeg
ffmpeg -version  # Verificar
```

macOS:
```bash
brew install ffmpeg
ffmpeg -version
```

Windows:
1. Download em https://ffmpeg.org/download.html
2. Extrair e adicionar ao PATH
3. Testar: `ffmpeg -version`

---

### Python não encontrado

**Erro:** `python: command not found` ou `python3: command not found`

**Solução:**

```bash
# Verificar instalação
python --version
python3 --version

# Se não tiver, instalar
sudo apt install python3  # Linux
brew install python3      # macOS
# Windows: https://www.python.org
```

---

### Bibliotecas Python faltando

**Erro:** `ModuleNotFoundError: No module named 'librosa'`

**Solução:**

```bash
# Ativar ambiente virtual
source lia_env/bin/activate  # Linux/macOS
.\lia_env\Scripts\activate   # Windows

# Instalar dependências
pip install librosa soundfile scipy numpy
pip install opencv-python moviepy
pip install pydub matplotlib tqdm pyyaml
```

**Se ainda der erro:**
```bash
pip install --upgrade pip
pip install --no-cache-dir librosa
```

---

### GPU/CUDA não reconhecida

**Erro:** `CUDA not found` ou `torch.cuda.is_available() == False`

**Verificar:**
```bash
# Checar NVIDIA drivers
nvidia-smi

# Se não funcionar, instalar drivers
# NVIDIA: https://www.nvidia.com/Download/driverDetails.aspx
```

**Reinstalar PyTorch com CUDA:**
```bash
# Remover versão CPU
pip uninstall torch torchaudio torchvision -y

# Instalar com CUDA 11.8
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Verificar
python -c "import torch; print('GPU OK' if torch.cuda.is_available() else 'CPU')"
```

---

## 🎬 Problemas com Vídeos

### Formato de vídeo não suportado

**Erro:** `Unknown encoder 'h264'` ou `Unrecognized '...' action`

**Solução:**

Converter para MP4 primeiro:
```bash
ffmpeg -i video.mkv -c:v libx264 -preset medium -c:a aac video.mp4
```

Formatos suportados:
- ✅ MP4, MKV, AVI, MOV
- ⚠️ FLV, WMV (pode precisar conversão)

---

### Áudio fora de sincronização

**Problema:** Áudio não fica sincronizado com vídeo

**Soluções:**

1. **Verificar duração:**
```bash
ffprobe -v error -show_entries format=duration video.mp4
ffprobe -v error -show_entries format=duration audio.wav
```

2. **Ajustar velocidade do áudio:**
```bash
# Acelerar 2%
ffmpeg -i audio.wav -filter:a "atempo=1.02" audio_adjusted.wav

# Desacelerar 2%
ffmpeg -i audio.wav -filter:a "atempo=0.98" audio_adjusted.wav
```

3. **Adicionar atraso:**
```bash
# Atraso de 500ms
ffmpeg -i audio.wav -af "adelay=500|500" audio_delayed.wav
```

---

### Vídeo muito grande

**Problema:** Arquivo final é muito grande

**Soluções:**

1. **Reduzir qualidade:**
```bash
ffmpeg -i video_grande.mp4 -c:v libx264 -preset slow -b:v 1500k video_pequeno.mp4
```

2. **Remuxar sem recodificar:**
```bash
ffmpeg -i video_grande.mp4 -c copy -movflags +faststart video_otimizado.mp4
```

3. **Remover faixa de áudio extra:**
```bash
ffmpeg -i video.mp4 -c:v copy -c:a aac -map 0:v:0 -map 0:a:0 video_limpo.mp4
```

---

### Qualidade de áudio ruim

**Problema:** Áudio extraído soa baixa qualidade

**Soluções:**

1. **Extrair com qualidade máxima:**
```bash
ffmpeg -i video.mp4 -q:a 0 audio_melhor.wav
```

2. **Usar amostra melhor:**
   - Escolher trecho com fala claramente audível
   - Sem música ao fundo
   - Pelo menos 10-15 segundos

3. **Isolar voz:**
```bash
python scripts/isolate_voice.py --input audio.wav --reduction 25
```

---

## 🎤 Problemas com Síntese de Voz

### Voz soa robótica

**Problema:** Dublagem soa artificial ou mecânica

**Soluções:**

1. **Usar prompt emocional:**
   - Veja: `prompts/EMOTIONAL_PROMPTS.md`
   - Adicione emoção específica (soft, emotional, intimate)

2. **Melhorar amostra de voz:**
   - Use trecho mais natural
   - Evite gravações em estúdio muito processadas

3. **Aumentar tempo de síntese:**
   - GPT-SoVITS geralmente produz melhor qualidade
   - Leva mais tempo, mas vale a pena

4. **Ajustar parâmetros:**
```bash
# Reduzir velocidade de síntese (mais emocional)
# Menos processamento
# Preservar mais características originais
```

---

### Voz não mantém características do membro

**Problema:** Não parece BTS

**Soluções:**

1. **Amostra de voz inadequada:**
   - Coletar novo sample do membro específico
   - Garantir que é realmente a voz dele
   - 15-30 segundos é ideal

2. **Usar prompt com características do membro:**
   - Veja: `prompts/EMOTIONAL_PROMPTS.md`
   - Há prompts específicos por membro

3. **Engine não preserva bem:**
   - Tentar com GPT-SoVITS em vez de OpenVoice
   - Isso melhora preservação de características

---

### Saída muito lenta

**Problema:** Síntese leva muito tempo

**Soluções:**

1. **Verificar GPU:**
```bash
nvidia-smi
# Deve mostrar GPU usage > 0%
```

2. **Se usando CPU, mudar para GPU:**
```bash
export DEVICE=cuda
```

3. **Usar engine mais rápido:**
   - OpenVoice é 5x mais rápido que GPT-SoVITS
   - XTTS também é rápido

4. **Reduzir tamanho da entrada:**
   - Processar em chunks de 1-2 minutos
   - Depois concatenar

---

## 🎞️ Problemas com Lip-Sync

### Wav2Lip não funciona

**Erro:** `Wav2Lip not found` ou importação falha

**Soluções:**

1. **Instalar Wav2Lip:**
```bash
git clone https://github.com/justinhjy1004/AnyGAN.git
# Ou usar versão simplificada
pip install pyttsx3 dlib pretrainedmodels
```

2. **Usar fallback (sem lip-sync):**
```bash
python scripts/sync_video.py --video v.mp4 --audio a.wav --output out.mp4
# Sem flag --lipSync
```

3. **Para entrevistas/vlogs:**
   - Lip-sync não é necessário
   - Usar sync simples é mais rápido

---

### Boca não sincroniza bem

**Problema:** Movimentos de boca fora de tempo

**Soluções:**

1. **Verificar timing do áudio:**
```bash
# Áudio pode estar atrasado
ffmpeg -i audio.wav -af "adelay=100|100" audio_ajustado.wav
```

2. **Usar modelo melhor:**
   - Wav2Lip GAN (melhor qualidade)
   - Talker (alternativa)

3. **Para conteúdo não-facial:**
   - Entrevista sem close-up: skip lip-sync
   - Muito mais rápido

---

## 💾 Problemas de Espaço em Disco

### Disco cheio

**Problema:** "No space left on device"

**Soluções:**

1. **Limpar arquivos temporários:**
```bash
rm -rf projects/*/temp/*
```

2. **Remover modelos não usados:**
```bash
rm -rf models/*
# Deixar só os que precisa
```

3. **Compactar antigos:**
```bash
tar -czf projects_archive.tar.gz projects/
rm -rf projects/
```

### Espaço para modelos

Modelos TTS ocupam:
- GPT-SoVITS: ~1.5GB
- OpenVoice: ~500MB
- RVC: ~1GB
- Fish Speech: ~2GB

**Mínimo recomendado: 10GB livres**

---

## 🔧 Problemas Gerais

### Script não executa

**Erro:** `Permission denied` ao executar script

**Solução:**

```bash
# Dar permissão de execução
chmod +x scripts/*.py

# Ou executar com python
python scripts/extract_audio.py
```

---

### Comando não encontrado

**Erro:** `command not found: python` (mas python3 funciona)

**Solução:**

Criar alias:
```bash
# Adicionar a ~/.bashrc ou ~/.zshrc
alias python=python3

# Depois:
source ~/.bashrc
```

---

### Out of Memory

**Erro:** `CUDA out of memory` ou `MemoryError`

**Soluções:**

1. **Usar CPU:**
```bash
export DEVICE=cpu
```

2. **Reduzir batch size:**
```bash
export BATCH_SIZE=1
```

3. **Processar em chunks menores:**
   - Dividir áudio em 30-60 segundos
   - Processar separadamente
   - Concatenar resultado

4. **Fechar outros programas:**
   - Liberar RAM/VRAM
   - Exemplo: Fechar Chrome, etc

---

### Erro misterioso

**Para troubleshoot:**

1. **Verificar versões:**
```bash
python --version
ffmpeg -version
pip list | grep -E "torch|librosa|scipy"
```

2. **Logs detalhados:**
```bash
# Executar com debug
python -u scripts/extract_audio.py video.mp4 -v

# Guardar logs
python scripts/script.py > debug.log 2>&1
```

3. **Criar issue no GitHub:**
   - Incluir logs completos
   - Sistema operacional
   - Versões de software
   - Comando que falhou

---

## 📞 Suporte

Se o problema persiste:

1. ✅ Consulte a [documentação completa](README.md)
2. ✅ Veja exemplos em `projects/`
3. ✅ Leia [SETUP.md](SETUP.md)
4. ✅ Abra uma issue no GitHub com logs

---

## 🔗 Links Úteis

- [FFmpeg Documentation](https://ffmpeg.org/documentation.html)
- [LibROSA Docs](https://librosa.org)
- [PyTorch Install](https://pytorch.org/get-started/locally/)
- [GPT-SoVITS GitHub](https://github.com/RVC-Boss/GPT-SoVITS)
- [Wav2Lip GitHub](https://github.com/justinhjy1004/AnyGAN)
