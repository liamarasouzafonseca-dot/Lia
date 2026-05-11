# Getting Started — Como Começar

Guia rápido para começar com Lia.

---

## 🚀 Setup Inicial (5 minutos)

### 1. Clone ou prepare o repositório

```bash
cd Lia
```

### 2. Execute o script de setup

```bash
bash setup.sh
```

Isso irá:
- ✅ Criar ambiente virtual
- ✅ Instalar dependências
- ✅ Verificar FFmpeg
- ✅ Preparar estrutura

### 3. Ative o ambiente

```bash
source lia_env/bin/activate
```

---

## 📹 Seu Primeiro Vídeo Traduzido

### Passo 1: Prepare o projeto

```bash
# Criar diretório
mkdir -p projects/bts_interview_001/{input,output,temp}

# Copiar vídeo para input/
cp seu_video.mp4 projects/bts_interview_001/input/
```

### Passo 2: Extraia áudio

```bash
python scripts/extract_audio.py \
  projects/bts_interview_001/input/seu_video.mp4 \
  -o projects/bts_interview_001/temp/audio.wav
```

### Passo 3: Colete amostra de voz

Extraia 15-30 segundos de voz clara do membro:

```bash
ffmpeg -i projects/bts_interview_001/input/seu_video.mp4 \
  -ss 00:02:30 -t 20 \
  projects/bts_interview_001/input/voice_sample.wav
```

### Passo 4: Traduza o conteúdo

- Transcreva/traduza manualmente o texto
- Aproveite para adaptar emocionalmente
- Salve em: `projects/bts_interview_001/temp/traducao.txt`

### Passo 5: Gere a dublagem

Use o engine escolhido (ex: OpenVoice):

```bash
python scripts/generate_dub.py \
  --file projects/bts_interview_001/temp/traducao.txt \
  --reference projects/bts_interview_001/input/voice_sample.wav \
  --output projects/bts_interview_001/temp/dubbed.wav \
  --engine openvoice
```

### Passo 6: Sincronize com vídeo

```bash
python scripts/sync_video.py \
  --video projects/bts_interview_001/input/seu_video.mp4 \
  --audio projects/bts_interview_001/temp/dubbed.wav \
  --output projects/bts_interview_001/output/traduzido.mp4
```

### ✅ Pronto!

Seu vídeo traduzido está em:
```
projects/bts_interview_001/output/traduzido.mp4
```

---

## 💡 Dicas Importantes

### 1. Qualidade da Amostra = Qualidade do Clone
- Use fala clara (sem música)
- 15-30 segundos é ideal
- Volume consistente

### 2. Priorize Emoção > Tradução Literal
- Ajuste o prompt para emoção
- Veja: `prompts/EMOTIONAL_PROMPTS.md`
- Tradução manual geralmente funciona melhor

### 3. Teste Primeiro
- Comece com vídeo curto (1-2 min)
- Ajuste parâmetros
- Depois faça full-size

### 4. Use GPU se Possível
- Muito mais rápido
- Verificar: `nvidia-smi`
- Se não tiver, CPU também funciona (mais lento)

---

## 📚 Documentação Completa

### Essencial
- [SETUP.md](docs/SETUP.md) — Instalação detalhada
- [WORKFLOW.md](docs/WORKFLOW.md) — Processo passo a passo
- [EMOTIONAL_PROMPTS.md](prompts/EMOTIONAL_PROMPTS.md) — Prompts otimizados

### Avançado
- [TOOLS_COMPARISON.md](docs/TOOLS_COMPARISON.md) — Comparação de engines
- [TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) — Solução de problemas
- [config.json](config/config.json) — Configurações do sistema

---

## 🎵 Exemplo Real

**Cenário:** Traduzir 3min de entrevista do Jungkook

**Timeline:**
1. Setup: 5 min
2. Preparação: 5 min
3. Extração: 2 min
4. Tradução: 10-20 min
5. Síntese: 5-10 min (OpenVoice) ou 15-30 min (GPT-SoVITS)
6. Sincronização: 5 min
7. **Total: ~45-60 min**

---

## ❓ FAQ Rápido

**P: Que engine usar?**
A: GPT-SoVITS para máxima qualidade emocional, OpenVoice para rapidez.

**P: E se não tiver GPU?**
A: Funciona em CPU(mais lento). Use OpenVoice ou XTTS.

**P: Preciso de permissão BTS?**
A: Este é um projeto fan-made educacional. Respeite copyrights.

**P: Posso vender os vídeos traduzidos?**
A: Não (copyright). Compartilhe com comunidade ARMY apenas.

---

## 🎬 Próximas Etapas

1. ✅ Completar setup inicial
2. ✅ Preparar seu primeiro projeto
3. ✅ Ler [WORKFLOW.md](docs/WORKFLOW.md)
4. ✅ Customizar prompts em [EMOTIONAL_PROMPTS.md](prompts/EMOTIONAL_PROMPTS.md)
5. ✅ Processar vários vídeos (batch_process.py)

---

**Precisa de ajuda?** Veja [TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) 🆘
