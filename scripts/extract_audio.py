#!/usr/bin/env python3
"""
extract_audio.py - Extrai áudio de vídeos

Uso:
    python extract_audio.py input_video.mp4
    python extract_audio.py input_video.mp4 --output audio.wav --quality 9
"""

import argparse
import subprocess
import os
from pathlib import Path


def extract_audio(input_video, output_audio=None, quality=9):
    """
    Extrai áudio de um vídeo.
    
    Args:
        input_video: Caminho do vídeo
        output_audio: Caminho de saída (padrão: input_video.wav)
        quality: Qualidade de áudio (0-9, 9=melhor)
    """
    
    if not os.path.exists(input_video):
        print(f"❌ Erro: Arquivo não encontrado: {input_video}")
        return False
    
    if output_audio is None:
        output_audio = Path(input_video).stem + ".wav"
    
    print(f"🎬 Extraindo áudio de: {input_video}")
    print(f"📁 Destino: {output_audio}")
    print(f"⚙️ Qualidade: {quality}/9")
    
    try:
        cmd = [
            "ffmpeg",
            "-i", input_video,
            "-q:a", str(quality),
            "-n",
            output_audio
        ]
        
        subprocess.run(cmd, check=True, capture_output=True)
        
        # Verificar tamanho do arquivo
        size_mb = os.path.getsize(output_audio) / (1024 * 1024)
        print(f"✅ Sucesso! Arquivo: {size_mb:.2f} MB")
        print(f"📍 Salvo em: {os.path.abspath(output_audio)}")
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro ao extrair áudio: {e}")
        if os.path.exists(output_audio):
            os.remove(output_audio)
        return False
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        return False


def verify_audio(audio_file):
    """Verifica informações do áudio extraído."""
    try:
        result = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries",
             "format=duration,bit_rate", "-show_entries",
             "stream=codec_type,sample_rate,channels",
             "-of", "csv=p=0", audio_file],
            capture_output=True,
            text=True,
            check=True
        )
        print(f"📊 Informações do áudio:")
        print(result.stdout)
    except Exception as e:
        print(f"⚠️ Não foi possível verificar áudio: {e}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Extrai áudio de vídeos"
    )
    parser.add_argument(
        "input",
        help="Arquivo de vídeo"
    )
    parser.add_argument(
        "-o", "--output",
        help="Arquivo de saída (padrão: input.wav)"
    )
    parser.add_argument(
        "-q", "--quality",
        type=int,
        default=9,
        help="Qualidade (0-9, padrão: 9)"
    )
    parser.add_argument(
        "-v", "--verify",
        action="store_true",
        help="Verificar informações do áudio"
    )
    
    args = parser.parse_args()
    
    success = extract_audio(args.input, args.output, args.quality)
    
    if success and args.verify:
        output = args.output or Path(args.input).stem + ".wav"
        verify_audio(output)
    
    exit(0 if success else 1)
