# 📖 Workflow — Guia Passo a Passo

Tutorial completo para traduzir um vídeo do BTS do início ao fim.

---

## 🎯 Visão Geral do Processo

```
1. Preparação → 2. Extração → 3. Tradução → 4. Síntese → 5. Sincronização → 6. Finalização
```

**Tempo total:** 30 min a 2h (depende da ferramenta e comprimento do vídeo)

---

## PASSO 1: Preparação

### 1.1 Organizar Projeto

```bash
# Criar diretório do projeto
mkdir -p projects/meu_projeto/{input,output,temp}

# Estrutura final
projects/meu_projeto/
├── input/
│   ├── original_video.mp4
│   └── voice_reference.wav      # Amostra de voz (10-30s)
├── output/
│   └── traduzido.mp4
├── temp/
│   ├── audio_completo.wav
│   ├── isolado_voz.wav
│   ├── transcricao.txt
│   ├── traducao.txt
│   └── dubbed_audio.wav
└── config.json
```

### 1.2 Coletar Amostra de Voz

A qualidade da amostra = qualidade do clone.

**Bom:**
- ✅ Fala clara e natural (10-30 segundos)
- ✅ Sem música ao fundo
- ✅ Volume consistente
- ✅ Emoção similar ao que será dublado

**Ruim:**
- ❌ Música ao fundo
- ❌ Ruído de estúdio
- ❌ Muito reverb
- ❌ Qualidade baixa

```bash
# Extrair trecho de vídeo para amostra
ffmpeg -i projects/meu_projeto/input/original_video.mp4 \
  -ss 00:01:30 -t 15 \
  -q:a 9 -n \
  projects/meu_projeto/input/voice_reference.wav
```

### 1.3 Criar Config do Projeto

```json
{
  "project_name": "BTS_Interview_EP123",
  "member": "jungkook",
  "content_type": "entrevista",
  "language_source": "ko",
  "language_target": "pt-BR",
  "tts_engine": "gptsovits",
  "emotional_mode": true,
  "preserve_quality": true,
  "voice_reference": "input/voice_reference.wav",
  "output_format": "mp4",
  "target_quality": "1080p"
}
```

Salvar em: `projects/meu_projeto/config.json`

---

## PASSO 2: Extração de Áudio

### 2.1 Extrair Áudio Completo

```bash
# Extrair áudio em WAV
ffmpeg -i projects/meu_projeto/input/original_video.mp4 \
  -q:a 9 \
  projects/meu_projeto/temp/audio_completo.wav

# Verificar
ffprobe -v error -show_entries format=duration \
  projects/meu_projeto/temp/audio_completo.wav
```

### 2.2 Isolar Voz Principal (Opcional mas Recomendado)

Melhora a qualidade da síntese.

```bash
# Usando librosa + scipy (script Python)
python scripts/isolate_voice.py \
  --input projects/meu_projeto/temp/audio_completo.wav \
  --output projects/meu_projeto/temp/isolado_voz.wav \
  --reduction_db 20
```

---

## PASSO 3: Transcrição e Tradução

### 3.1 Transcrever Conteúdo Original

Opção A: Manualmente (mais preciso para emoção)
Opção B: Usar Whisper (mais rápido)

```bash
# Usar Whisper para transcrever
pip install openai-whisper

whisper projects/meu_projeto/temp/audio_completo.wav \
  --language ko \
  --output_format txt \
  --output_dir projects/meu_projeto/temp/
```

Resultado: `audio_completo.txt` em coreano

### 3.2 Traduzir Manualmente (RECOMENDADO)

**Por que?** Porque IA traduzindo direto perde:
- Delicadeza
- Romantismo
- Nuances culturais
- Emoção

**Como:**
1. Leia a transcrição/tradução automática
2. Ajuste para português natural
3. Marque emoticalmente ([suave], [intenso], [pausa emocional])
4. Salve em: `projects/meu_projeto/temp/traducao.txt`

**Exemplo:**

```
ORIGINAL (Coreano):
안녕하세요, 저는 정국입니다. [suave] 오늘 여러분과 함께...

TRADUÇÃO:
Olá, eu sou Jungkook. [suave durante] É um prazer estar aqui com vocês hoje...
```

### 3.3 Traduzir com IA (Se preferir Automático)

```bash
# Usando OpenAI ou Google Translate
python scripts/auto_translate.py \
  --input projects/meu_projeto/temp/audio_completo.txt \
  --source_lang ko \
  --target_lang pt-BR \
  --output projects/meu_projeto/temp/traducao.txt
```

---

## PASSO 4: Síntese de Voz (Dublagem)

### 4.1 Com GPT-SoVITS (Recomendado)

```bash
# Ativar ambiente GPT-SoVITS
cd GPT-SoVITS
source activate

# Gerar áudio dublado
python inference_main.py \
  --text "$(cat /workspaces/Lia/projects/meu_projeto/temp/traducao.txt)" \
  --text_lang pt \
  --ref_audio /workspaces/Lia/projects/meu_projeto/input/voice_reference.wav \
  --ref_text "descrição emocional" \
  --output_path /workspaces/Lia/projects/meu_projeto/temp/dubbed_audio.wav
```

### 4.2 Com OpenVoice

```python
from openvoice import se_extractor, tts_engine

# Extrair características de voz
speaker_emb = se_extractor.get_speaker_embedding(
    "projects/meu_projeto/input/voice_reference.wav"
)

# Ler tradução
with open("projects/meu_projeto/temp/traducao.txt", "r") as f:
    text = f.read()

# Gerar áudio
tts_engine.tts(
    text,
    speaker_emb,
    "projects/meu_projeto/temp/dubbed_audio.wav",
    language="pt"
)
```

### 4.3 Com RVC (Retrieval-based Voice Conversion)

```bash
# Se já tem áudio em português (de outro dublador)
python infer-web.py \
  --input_path projects/meu_projeto/temp/audio_pt.wav \
  --model_path models/jungkook_voice.pth \
  --output_path projects/meu_projeto/temp/dubbed_audio.wav
```

---

## PASSO 5: Sincronização com Vídeo

### 5.1 Sincronização Labial (Lip-sync)

```bash
# Usando Wav2Lip
python scripts/sync_video.py \
  --video projects/meu_projeto/input/original_video.mp4 \
  --audio projects/meu_projeto/temp/dubbed_audio.wav \
  --output projects/meu_projeto/temp/video_sincronizado.mp4 \
  --sync_model wav2lip_gan
```

### 5.2 Sem Sincronização Labial (Mais Rápido)

Se o vídeo não mostra boca (entrevista, performance ampla, etc):

```bash
# Simplesmente substituir áudio
ffmpeg -i projects/meu_projeto/input/original_video.mp4 \
  -i projects/meu_projeto/temp/dubbed_audio.wav \
  -c:v copy \
  -c:a aac \
  -map 0:v:0 -map 1:a:0 \
  projects/meu_projeto/output/traduzido.mp4
```

### 5.3 Ajuste de Timing (Se Necessário)

Se o áudio está fora de sincronismo:

```bash
# Acelerar ou desacelerar áudio
ffmpeg -i projects/meu_projeto/temp/dubbed_audio.wav \
  -filter:a "atempo=1.02" \
  projects/meu_projeto/temp/dubbed_audio_adjusted.wav
```

---

## PASSO 6: Finalização e Qualidade

### 6.1 Verificar Qualidade

```bash
# Testar em player local
ffplay projects/meu_projeto/output/traduzido.mp4

# Ou com ffprobe
ffprobe -v error -show_entries stream=codec_type,bit_rate,duration \
  projects/meu_projeto/output/traduzido.mp4
```

### 6.2 Otimizar para Upload

```bash
# Remuxar para melhor compatibilidade
ffmpeg -i projects/meu_projeto/output/traduzido.mp4 \
  -c copy \
  -movflags +faststart \
  projects/meu_projeto/output/traduzido_final.mp4
```

### 6.3 Adicionar Metadados

```bash
# Adicionar título e descrição
ffmpeg -i projects/meu_projeto/output/traduzido_final.mp4 \
  -metadata title="[PT-BR] Título do vídeo" \
  -metadata author="Lia Project" \
  -c copy \
  projects/meu_projeto/output/traduzido_metadata.mp4
```

---

## 🔧 Troubleshooting Rápido

| Problema | Solução |
|----------|---------|
| Áudio fora de sync | Ajuste tempo com `atempo` filter |
| Voz soa robótica | Use GPT-SoVITS, ajuste prompt emocional |
| Ruído de fundo | Use `isolate_voice.py` antes de sintetizar |
| Vídeo travando | Reduza qualidade ou use hardware acceleration |
| Boca não sincroniza | Use Wav2Lip com melhor modelo |

---

## 📊 Checklist Final

```
✅ Projeto organizado
✅ Amostra de voz coletada
✅ Áudio extraído
✅ Tradução feita
✅ Síntese concluída
✅ Vídeo sincronizado
✅ Qualidade verificada
✅ Metadados adicionados
✅ Arquivo final pronto
```

---

## ⏱️ Tempos Aproximados

| Etapa | Tempo |
|-------|-------|
| Preparação | 5-10 min |
| Extração | 2-5 min |
| Transcrição | 5-10 min |
| Tradução | 10-30 min |
| Síntese | 5-30 min* |
| Sincronização | 5-60 min* |
| Finalização | 5-10 min |
| **TOTAL** | **45-175 min** |

*Depende da ferramenta e GPU

---

**Pronto!** Seu vídeo traduzido está em: `projects/meu_projeto/output/traduzido_metadata.mp4`
