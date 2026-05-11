#!/usr/bin/env python3
"""
sync_video.py - Sincroniza áudio dublado com vídeo

Uso:
    python sync_video.py --video original.mp4 --audio dubbed.wav --output final.mp4
    python sync_video.py --video original.mp4 --audio dubbed.wav --lipSync
"""

import argparse
import subprocess
import os
from pathlib import Path


def sync_audio_simple(video_path, audio_path, output_path):
    """
    Substitui áudio do vídeo (sem lip-sync).
    Mais rápido, ideal para entrevistas/vlogs.
    """
    print(f"🎬 Substituindo áudio no vídeo...")
    print(f"📹 Video: {video_path}")
    print(f"🔊 Áudio: {audio_path}")
    
    try:
        # FFmpeg: substituir áudio
        cmd = [
            "ffmpeg",
            "-i", video_path,
            "-i", audio_path,
            "-c:v", "copy",
            "-c:a", "aac",
            "-map", "0:v:0",
            "-map", "1:a:0",
            "-shortest",
            "-y",
            output_path
        ]
        
        subprocess.run(cmd, check=True)
        
        # Verificar
        size_mb = os.path.getsize(output_path) / (1024 * 1024)
        print(f"✅ Sucesso! Arquivo: {size_mb:.2f} MB")
        print(f"📍 Salvo em: {os.path.abspath(output_path)}")
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro: {e}")
        if os.path.exists(output_path):
            os.remove(output_path)
        return False


def sync_audio_with_lipsync(video_path, audio_path, output_path):
    """
    Sincroniza áudio com movimentos de boca (lip-sync).
    Requer Wav2Lip ou similar.
    
    Nota: Implementação simplificada - requer setup adicional.
    """
    print(f"👄 Sincronizando com movimentos de boca...")
    print(f"⚠️ Lip-sync requer setup adicional (Wav2Lip)")
    print(f"💡 Veja: docs/SETUP.md para instruções detalhadas")
    
    try:
        # Aqui entraria a lógica do Wav2Lip
        # Por simplicidade, fazemos o fallback para sync simples
        print("⚠️ Usando fallback: sync de áudio simple")
        return sync_audio_simple(video_path, audio_path, output_path)
        
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False


def adjust_audio_timing(audio_path, output_path, speed_factor=1.0, delay_ms=0):
    """
    Ajusta velocidade ou delay do áudio.
    
    Args:
        speed_factor: 1.02 = 2% mais rápido
        delay_ms: Atraso em milissegundos
    """
    print(f"⏱️ Ajustando timing do áudio...")
    print(f"🔧 Velocidade: {speed_factor}x, Atraso: {delay_ms}ms")
    
    try:
        filters = []
        
        if speed_factor != 1.0:
            filters.append(f"atempo={speed_factor}")
        
        if delay_ms > 0:
            delay_s = delay_ms / 1000.0
            filters.append(f"adelay={int(delay_ms)}|{int(delay_ms)}")
        
        filter_complex = ",".join(filters) if filters else ""
        
        cmd = [
            "ffmpeg",
            "-i", audio_path,
            "-y"
        ]
        
        if filter_complex:
            cmd.extend(["-af", filter_complex])
        
        cmd.append(output_path)
        
        subprocess.run(cmd, check=True, capture_output=True)
        print("✅ Áudio ajustado com sucesso")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False


def optimize_output(input_path, output_path, quality="high"):
    """
    Otimiza vídeo final para upload.
    """
    print(f"🎬 Otimizando vídeo ({quality} quality)...")
    
    bitrates = {
        "high": "2500k",
        "medium": "1500k",
        "low": "800k"
    }
    
    bitrate = bitrates.get(quality, "2500k")
    
    try:
        cmd = [
            "ffmpeg",
            "-i", input_path,
            "-c:v", "libx264",
            "-preset", "slow" if quality == "high" else "medium",
            "-b:v", bitrate,
            "-c:a", "aac",
            "-b:a", "192k",
            "-movflags", "+faststart",
            "-y",
            output_path
        ]
        
        subprocess.run(cmd, check=True, capture_output=True)
        
        size_original = os.path.getsize(input_path) / (1024 * 1024)
        size_optimizado = os.path.getsize(output_path) / (1024 * 1024)
        
        print(f"✅ Otimizado!")
        print(f"   Antes: {size_original:.2f} MB")
        print(f"   Depois: {size_optimizado:.2f} MB")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False


def sync_video(
    video_path,
    audio_path,
    output_path,
    with_lipsync=False,
    optimize=False,
    quality="high"
):
    """
    Sincroniza áudio com vídeo.
    """
    
    # Validações
    if not os.path.exists(video_path):
        print(f"❌ Vídeo não encontrado: {video_path}")
        return False
    
    if not os.path.exists(audio_path):
        print(f"❌ Áudio não encontrado: {audio_path}")
        return False
    
    print(f"\n{'='*50}")
    print(f"🎬 Sincronizador de Vídeo - Lia Project")
    print(f"{'='*50}\n")
    
    # Sincronizar
    if with_lipsync:
        success = sync_audio_with_lipsync(video_path, audio_path, output_path)
    else:
        success = sync_audio_simple(video_path, audio_path, output_path)
    
    if not success:
        return False
    
    # Otimizar (opcional)
    if optimize and os.path.exists(output_path):
        optimized_path = output_path.replace(".mp4", "_optimized.mp4")
        if optimize_output(output_path, optimized_path, quality):
            os.replace(optimized_path, output_path)
            print(f"✅ Pipeline completo finalizado!")
            return True
    
    print(f"✅ Sincronização concluída!")
    print(f"📹 Vídeo final: {os.path.abspath(output_path)}")
    
    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Sincroniza áudio dublado com vídeo"
    )
    parser.add_argument(
        "--video",
        required=True,
        help="Vídeo original (MP4)"
    )
    parser.add_argument(
        "--audio",
        required=True,
        help="Áudio dublado (WAV)"
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Vídeo final (MP4)"
    )
    parser.add_argument(
        "--lipSync",
        action="store_true",
        help="Aplicar lip-sync (mais lento)"
    )
    parser.add_argument(
        "--optimize",
        action="store_true",
        help="Otimizar vídeo final"
    )
    parser.add_argument(
        "--quality",
        choices=["high", "medium", "low"],
        default="high",
        help="Qualidade (se --optimize)"
    )
    
    args = parser.parse_args()
    
    success = sync_video(
        args.video,
        args.audio,
        args.output,
        with_lipsync=args.lipSync,
        optimize=args.optimize,
        quality=args.quality
    )
    
    exit(0 if success else 1)
