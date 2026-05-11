#!/usr/bin/env python3
"""
generate_dub.py - Gera dublagem usando TTS

Uso:
    python generate_dub.py --text "seu texto" --member jungkook
    python generate_dub.py --file transcription.txt --member taehyung --engine gptsovits
"""

import argparse
import os
import json
from pathlib import Path


def load_config():
    """Carrega configuração do projeto."""
    config_path = Path(__file__).parent.parent / "config" / "config.json"
    with open(config_path, "r") as f:
        return json.load(f)


def generate_with_gptsovits(text, reference_audio, output_audio, member="jungkook"):
    """
    Gera áudio usando GPT-SoVITS.
    
    Requer instalação: https://github.com/RVC-Boss/GPT-SoVITS
    """
    print("🎤 Usando GPT-SoVITS para síntese...")
    
    try:
        # Tentar importar (assume que GP-SoVTS está instalado)
        # Este é um exemplo - a implementação exata depende da versão
        
        print(f"📝 Texto: {text[:100]}...")
        print(f"🎵 Membro: {member}")
        print(f"📁 Referência: {reference_audio}")
        
        print("⚠️ Para usar GPT-SoVITS, siga as instruções em docs/SETUP.md")
        print("💡 Você pode usar a interface web ou API disponível.")
        
        return False
        
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False


def generate_with_openvoice(text, reference_audio, output_audio):
    """
    Gera áudio usando OpenVoice.
    
    Requer instalação: pip install openvoice
    """
    print("🎤 Usando OpenVoice para síntese...")
    
    try:
        from openvoice import se_extractor, tts_engine
        
        print(f"📝 Texto: {text[:100]}...")
        print(f"📁 Referência: {reference_audio}")
        
        # Extrair características de voz
        print("🔍 Extraindo características de voz...")
        speaker_emb = se_extractor.get_speaker_embedding(reference_audio)
        
        # Gerar áudio
        print("⏳ Gerando áudio...")
        tts_engine.tts(text, speaker_emb, output_audio, language="pt")
        
        print(f"✅ Sucesso! Ficheiro: {output_audio}")
        return True
        
    except ImportError:
        print("❌ OpenVoice não instalado.")
        print("💡 Instale com: pip install openvoice")
        return False
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False


def generate_dub(
    text=None,
    text_file=None,
    reference_audio=None,
    output_audio=None,
    member="jungkook",
    engine="openvoice"
):
    """
    Gera dublagem usando engine especificado.
    
    Args:
        text: Texto para sintetizar
        text_file: Arquivo com texto
        reference_audio: Amostra de voz para clonar
        output_audio: Arquivo de saída
        member: Membro do BTS
        engine: Motor TTS (gptsovits, openvoice, rvc, etc)
    """
    
    # Validações
    if not text and not text_file:
        print("❌ Erro: Forneça --text ou --file")
        return False
    
    if text_file and os.path.exists(text_file):
        with open(text_file, "r") as f:
            text = f.read()
    
    if not reference_audio or not os.path.exists(reference_audio):
        print(f"❌ Erro: Arquivo de referência não encontrado")
        return False
    
    if output_audio is None:
        output_audio = f"dubbed_{member}.wav"
    
    print(f"\n{'='*50}")
    print(f"🎵 Gerador de Dublagem - Lia Project")
    print(f"{'='*50}")
    print(f"🎤 Motor: {engine}")
    print(f"👤 Membro: {member}")
    print(f"\n📝 Texto ({len(text)} caracteres):")
    print(f"   {text[:200]}...")
    print(f"\n📁 Referência: {reference_audio}")
    print(f"💾 Saída: {output_audio}")
    print(f"{'='*50}\n")
    
    # Executar
    if engine == "gptsovits":
        return generate_with_gptsovits(text, reference_audio, output_audio, member)
    elif engine == "openvoice":
        return generate_with_openvoice(text, reference_audio, output_audio)
    else:
        print(f"❌ Motor desconhecido: {engine}")
        return False


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Gera dublagem em português"
    )
    
    text_group = parser.add_mutually_exclusive_group(required=True)
    text_group.add_argument(
        "--text",
        help="Texto para sintetizar"
    )
    text_group.add_argument(
        "--file",
        help="Arquivo com texto"
    )
    
    parser.add_argument(
        "--reference",
        required=True,
        help="Amostra de voz (arquivo WAV)"
    )
    parser.add_argument(
        "--output",
        help="Arquivo de saída (padrão: dubbed_MEMBRO.wav)"
    )
    parser.add_argument(
        "--member",
        default="jungkook",
        help="Membro do BTS"
    )
    parser.add_argument(
        "--engine",
        default="openvoice",
        help="Motor TTS (gptsovits, openvoice, rvc)"
    )
    
    args = parser.parse_args()
    
    success = generate_dub(
        text=args.text,
        text_file=args.file,
        reference_audio=args.reference,
        output_audio=args.output,
        member=args.member,
        engine=args.engine
    )
    
    exit(0 if success else 1)
