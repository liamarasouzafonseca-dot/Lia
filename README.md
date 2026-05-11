# 🎤 Lia — Tradução Sincronizada de Vídeos BTS

Plataforma completa para traduzir vídeos do BTS para português mantendo a **voz original sincronizada**, a **identidade vocal** e a **qualidade emocional**.

## ✨ O que é Lia?

**Lia** é um projeto de código aberto que combina:
- 🎵 Síntese de voz com IA (GPT-SoVITS, OpenVoice, RVC)
- 🎬 Sincronização automática de vídeos
- 💝 Preservação de emoção e características vocais
- 📚 Guias e ferramentas completas

## 🎯 Resultado Final

Transformar:
```
Vídeo Original (Coreano)
        ↓ Lia
Vídeo Dublado em português (com voz do membro BTS)
```

---

## 🚀 Quick Start (5 minutos)

```bash
# 1. Setup
bash setup.sh

# 2. Ativar ambiente
source lia_env/bin/activate

# 3. Preparar projeto
mkdir -p projects/meu_video/{input,output,temp}
cp seu_video.mp4 projects/meu_video/input/

# 4. Extrair áudio
python scripts/extract_audio.py projects/meu_video/input/seu_video.mp4

# 5. Seguir: docs/GETTING_STARTED.md
```

Veja [**GETTING_STARTED.md**](docs/GETTING_STARTED.md) para guia completo!

---

## 📁 Estrutura do Projeto

```
Lia/
├── 📚 docs/
│   ├── GETTING_STARTED.md      ⭐ COMECE AQUI
│   ├── SETUP.md                 (Instalação)
│   ├── WORKFLOW.md              (Processo passo a passo)
│   ├── TOOLS_COMPARISON.md      (Comparação de engines)
│   └── TROUBLESHOOTING.md       (Solução de problemas)
│
├── 🎵 prompts/
│   ├── EMOTIONAL_PROMPTS.md     (Prompts otimizados)
│   ├── singing_prompts.txt      (Para músicas)
│   ├── talking_prompts.txt      (Para entrevistas)
│   └── member_profiles.json     (Características por membro)
│
├── 🔧 scripts/
│   ├── extract_audio.py         (Extrai áudio do vídeo)
│   ├── isolate_voice.py         (Isola voz principal)
│   ├── generate_dub.py          (Gera dublagem com IA)
│   ├── sync_video.py            (Sincroniza áudio+vídeo)
│   └── batch_process.py         (Processa múltiplos vídeos)
│
├── ⚙️ config/
│   ├── config.json              (Configuração principal)
│   └── member_voices.json       (Vozes dos membros)
│
├── 📁 projects/
│   ├── template_config.json     (Template de projeto)
│   └── [seus projetos aqui]
│
├── setup.sh                     (Setup automático)
├── requirements.txt             (Dependências Python)
└── README.md                    (Este arquivo)
```

---

## 📖 Documentação

### 🟢 Começar (Todos devem ler)
- **[GETTING_STARTED.md](docs/GETTING_STARTED.md)** — Início rápido em 5 minutos
- **[SETUP.md](docs/SETUP.md)** — Instalação completa das ferramentas

### 🔵 Usar (Processo prático)
- **[WORKFLOW.md](docs/WORKFLOW.md)** — Passo a passo detalhado
- **[EMOTIONAL_PROMPTS.md](prompts/EMOTIONAL_PROMPTS.md)** — Prompts para melhor qualidade

### 🟣 Avançado (Otimização)
- **[TOOLS_COMPARISON.md](docs/TOOLS_COMPARISON.md)** — Qual engine usar?
- **[TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)** — Soluções para erros

---

## 🛠️ Tecnologias

### Síntese de Voz
- **GPT-SoVITS** — Melhor qualidade emocional ⭐⭐⭐⭐⭐
- **OpenVoice** — Rápido e natural ⭐⭐⭐⭐
- **RVC** — Muito customizável ⭐⭐⭐⭐
- **Fish Speech** — Novo e excelente ⭐⭐⭐⭐⭐

### Processamento
- **FFmpeg** — Manipulação de vídeo
- **LibROSA** — Processamento de áudio
- **PyTorch** — Deep learning

### Sincronização
- **Wav2Lip** — Lip-sync automático
- **FFmpeg** — Substituição de áudio

---

## ⚙️ Requisitos

### Mínimo
- Python 3.8+
- FFmpeg
- RAM: 8GB
- Disco: 20GB

### Recomendado
- GPU NVIDIA (CUDA 11.8+)
- RAM: 16GB+
- Disco: 50GB+

---

## 💝 Como Funciona

### Pipeline Completo

```
1. Vídeo Original
   ↓
2. Extração de Áudio
   ↓
3. Tradução Emocional
   ↓
4. Síntese de Voz com IA
   ↓
5. Sincronização com Vídeo
   ↓
6. Vídeo Dublado Português
```

### Exemplo Real: Traduzir Entrevista 5min do Jungkook

**Entrada:** Video.mp4 (coreano)
**Saída:** Video_PT.mp4 (português, com voz do Jungkook)

**Tempo:** ~45-90 min (depende do engine)

---

## 🎯 Casos de Uso

✅ **Músicas** — Manter sincronia e emoção

✅ **Entrevistas** — Fala natural em português

✅ **Vlogs** — Conteúdo casual e autêntico

✅ **Behind-the-Scenes** — Autenticidade preservada

✅ **Performances** — Sincronização com movimentos

---

## 🔑 Características Principais

🎤 **Preservação Vocal**
- Mantém características únicas de cada membro
- Identidade vocal intacta
- Tom e timbre originais

💝 **Qualidade Emocional**
- Suavidade e warmth preservadas
- Vulnerabilidade e autenticidade
- Respirações e pausas naturais

🎬 **Sincronização**
- Áudio sincronizado com movimentos de boca
- Preservação de ritmo em músicas
- Naturalidade no resultado

📚 **Documentação Completa**
- Guias passo a passo
- Prompts otimizados por type de conteúdo
- Troubleshooting para problemas comuns

---

## 📊 Performance Comparativa

| Engine | Qualidade | Velocidade | Facilidade |
|--------|-----------|-----------|-----------|
| GPT-SoVITS | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ |
| OpenVoice | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| RVC | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| Fish Speech | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ |

---

## 🚀 Para Começar Agora

### Opção 1: Rápido (5 min)
```bash
bash setup.sh
source lia_env/bin/activate
cat docs/GETTING_STARTED.md
```

### Opção 2: Completo (15 min)
```bash
bash setup.sh
source lia_env/bin/activate
cat docs/SETUP.md
cat docs/WORKFLOW.md
```

### Opção 3: Do Zero
1. Leia [GETTING_STARTED.md](docs/GETTING_STARTED.md)
2. Execute [setup.sh](setup.sh)
3. Siga [WORKFLOW.md](docs/WORKFLOW.md)

---

## 📝 Exemplo de Uso

```bash
# 1. Criar projeto
mkdir -p projects/bts_interview/{input,output,temp}

# 2. Adicionar vídeo
cp entrevista.mp4 projects/bts_interview/input/

# 3. Extrair áudio
python scripts/extract_audio.py \
  projects/bts_interview/input/entrevista.mp4

# 4. Gerar dublagem (com seu texto traduzido)
python scripts/generate_dub.py \
  --file traducao.txt \
  --reference voice_sample.wav \
  --member jungkook

# 5. Sincronizar
python scripts/sync_video.py \
  --video projects/bts_interview/input/entrevista.mp4 \
  --audio dubbed.wav \
  --output projects/bts_interview/output/traduzido.mp4

# ✅ Pronto!
```

---

## 🎓 Aprendizado

Quer entender melhor? Leia:
- [Como funciona síntese de voz](docs/TOOLS_COMPARISON.md)
- [Prompts para melhor qualidade](prompts/EMOTIONAL_PROMPTS.md)
- [Troubleshooting de problemas](docs/TROUBLESHOOTING.md)

---

## 📜 Licença

Este projeto é para fins educacionais e fan appreciation.

Respeite os direitos autorais do BTS e HYBE.

---

## ❤️ Feito para a ARMY

Com ❤️ para todos os fãs do BTS que querem entender o conteúdo completamente.

---

## 🤝 Contribuições

Melhorias bem-vindas! Contribua com:
- Prompts melhores
- Scripts otimizados
- Documentação aprimorada
- Sugestões de features

---

## 📞 Perguntas?

1. ✅ Veja [TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)
2. ✅ Leia [GETTING_STARTED.md](docs/GETTING_STARTED.md)
3. ✅ Consulte [WORKFLOW.md](docs/WORKFLOW.md)

---

**Pronto? Comece com:** `bash setup.sh` 🎵
