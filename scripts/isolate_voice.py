#!/usr/bin/env python3
"""
isolate_voice.py - Isola voz principal usando separação de fontes

Uso:
    python isolate_voice.py --input audio.wav
    python isolate_voice.py --input audio.wav --model umxl --output vocal.wav
"""

import argparse
import os
import numpy as np
import librosa
import soundfile as sf
from pathlib import Path


def isolate_voice(
    input_audio,
    output_audio=None,
    model="umxl",
    reduction_db=20,
    sr=44100
):
    """
    Isola voz principal usando librosa/scipy.
    
    Args:
        input_audio: Arquivo de áudio
        output_audio: Arquivo de saída
        model: Modelo de separação
        reduction_db: Redução de fundo (dB)
        sr: Sample rate
    """
    
    if not os.path.exists(input_audio):
        print(f"❌ Erro: Arquivo não encontrado: {input_audio}")
        return False
    
    if output_audio is None:
        stem = Path(input_audio).stem
        output_audio = f"{stem}_vocal.wav"
    
    print(f"🎤 Isolando voz de: {input_audio}")
    print(f"📁 Destino: {output_audio}")
    print(f"🔧 Modelo: {model}")
    
    try:
        # Carregar áudio
        print("📖 Carregando áudio...")
        y, sr_loaded = librosa.load(input_audio, sr=sr, mono=False)
        
        if len(y.shape) > 1:
            y = np.mean(y, axis=0)
        
        # Computar STFT
        print("⚙️ Processando espectro...")
        D = librosa.stft(y)
        magnitude = np.abs(D)
        phase = np.angle(D)
        
        # Separação simplificada usando spectral gating
        # (Método simplificado - para melhor resultado, use spleeter ou demucs)
        
        # Detectar silence/background
        threshold = np.median(magnitude) * 0.3
        mask = magnitude > threshold
        
        # Aplicar mask suavizado
        from scipy.ndimage import gaussian_filter
        mask_smooth = gaussian_filter(
            mask.astype(float),
            sigma=2
        )
        
        # Reduzir fundo
        reduction_linear = 10 ** (-reduction_db / 20)
        magnitude_isolated = magnitude * mask_smooth
        magnitude_background = magnitude * (1 - mask_smooth)
        magnitude_isolated += magnitude_background * reduction_linear
        
        # Reconstruir áudio
        D_isolated = magnitude_isolated * np.exp(1j * phase)
        y_isolated = librosa.istft(D_isolated)
        
        # Normalizar
        y_isolated = y_isolated / np.max(np.abs(y_isolated))
        
        # Salvar
        print("💾 Salvando áudio isolado...")
        sf.write(output_audio, y_isolated, sr)
        
        size_mb = os.path.getsize(output_audio) / (1024 * 1024)
        print(f"✅ Sucesso! Arquivo: {size_mb:.2f} MB")
        print(f"📍 Salvo em: {os.path.abspath(output_audio)}")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro: {e}")
        if os.path.exists(output_audio):
            os.remove(output_audio)
        return False


def advanced_separation(input_audio, output_vocal, output_background):
    """
    Separação mais avançada usando spleeter (se disponível).
    
    Requer: pip install spleeter
    """
    try:
        from spleeter.separator import Separator
        
        print("🎵 Usando Spleeter para separação avançada...")
        
        separator = Separator("spleeter:2stems")
        output_dict = separator.separate_to_file(
            input_audio,
            output_path="temp_spleeter"
        )
        
        print("✅ Separação concluída com Spleeter")
        return True
        
    except ImportError:
        print("⚠️ Spleeter não instalado. Usando método simplificado.")
        return False


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Isola voz principal de áudio"
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Arquivo de áudio"
    )
    parser.add_argument(
        "--output",
        help="Arquivo de saída (padrão: input_vocal.wav)"
    )
    parser.add_argument(
        "--model",
        default="umxl",
        help="Modelo de separação"
    )
    parser.add_argument(
        "-r", "--reduction",
        type=int,
        default=20,
        help="Redução de fundo em dB (padrão: 20)"
    )
    parser.add_argument(
        "--sr",
        type=int,
        default=44100,
        help="Sample rate (padrão: 44100)"
    )
    
    args = parser.parse_args()
    
    success = isolate_voice(
        args.input,
        args.output,
        args.model,
        args.reduction,
        args.sr
    )
    
    exit(0 if success else 1)
