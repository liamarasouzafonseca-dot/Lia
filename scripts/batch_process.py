#!/usr/bin/env python3
"""
batch_process.py - Processa múltiplos vídeos em batch

Uso:
    python batch_process.py --projects-dir ./projects
    python batch_process.py --projects-dir ./projects --engine gptsovits
    python batch_process.py --list videos.txt
"""

import argparse
import os
import json
import subprocess
from pathlib import Path
from datetime import datetime


def load_project_config(project_dir):
    """Carrega config de um projeto."""
    config_path = Path(project_dir) / "config.json"
    if config_path.exists():
        with open(config_path, "r") as f:
            return json.load(f)
    return None


def process_single_video(project_dir, dry_run=False):
    """Processa um único projeto de vídeo."""
    
    project_name = os.path.basename(project_dir)
    config = load_project_config(project_dir)
    
    print(f"\n{'='*60}")
    print(f"📁 Projeto: {project_name}")
    print(f"{'='*60}")
    
    if not config:
        print(f"⚠️ Config não encontrado. Pulando...")
        return False
    
    input_dir = Path(project_dir) / "input"
    output_dir = Path(project_dir) / "output"
    temp_dir = Path(project_dir) / "temp"
    
    # Criar diretórios
    output_dir.mkdir(exist_ok=True)
    temp_dir.mkdir(exist_ok=True)
    
    # Procurar vídeo
    video_files = list(input_dir.glob("*.mp4")) + list(input_dir.glob("*.mkv"))
    
    if not video_files:
        print(f"❌ Nenhum vídeo encontrado em {input_dir}")
        return False
    
    video_path = video_files[0]
    print(f"📹 Vídeo: {video_path.name}")
    
    # 1. Extrair áudio
    audio_path = temp_dir / "audio.wav"
    print(f"\n[1/5] Extraindo áudio...")
    
    if not dry_run:
        result = subprocess.run(
            [
                "python", "scripts/extract_audio.py",
                str(video_path),
                "-o", str(audio_path)
            ],
            capture_output=True
        )
        if result.returncode != 0:
            print(f"❌ Erro ao extrair áudio")
            return False
        print(f"✅ Áudio extraído")
    else:
        print(f"[DRY RUN] Extrairia áudio para {audio_path}")
    
    # 2. Isolar voz
    vocal_path = temp_dir / "vocal.wav"
    print(f"\n[2/5] Isolando voz...")
    
    if not dry_run:
        result = subprocess.run(
            [
                "python", "scripts/isolate_voice.py",
                "--input", str(audio_path),
                "--output", str(vocal_path)
            ],
            capture_output=True
        )
        if result.returncode != 0:
            print(f"❌ Erro ao isolar voz")
            return False
        print(f"✅ Voz isolada")
    else:
        print(f"[DRY RUN] Isolaria voz para {vocal_path}")
    
    # 3. Gerar dublagem
    dubbed_path = temp_dir / "dubbed.wav"
    member = config.get("member", "jungkook")
    print(f"\n[3/5] Gerando dublagem ({member})...")
    print(f"⚠️ Nota: Esse passo requer input manual")
    print(f"💡 Use o script generate_dub.py com seu texto traduzido")
    
    # 4. Sincronizar
    synced_path = output_dir / f"{project_name}_dubbed.mp4"
    print(f"\n[4/5] Sincronizando vídeo...")
    
    if not dry_run and dubbed_path.exists():
        result = subprocess.run(
            [
                "python", "scripts/sync_video.py",
                "--video", str(video_path),
                "--audio", str(dubbed_path),
                "--output", str(synced_path)
            ],
            capture_output=True
        )
        if result.returncode != 0:
            print(f"❌ Erro ao sincronizar")
            return False
        print(f"✅ Sincronizado")
    else:
        print(f"[DRY RUN] Sincronizaria {video_path} com {dubbed_path}")
    
    # 5. Finalização
    print(f"\n[5/5] Finalizando...")
    print(f"✅ Processamento concluído!")
    print(f"📁 Saída: {synced_path}")
    
    return True


def batch_process(projects_dir=None, video_list=None, dry_run=False):
    """Processa múltiplos projetos."""
    
    projects = []
    
    if video_list:
        # Ler da lista
        with open(video_list, "r") as f:
            projects = [line.strip() for line in f if line.strip()]
    elif projects_dir:
        # Procurar em diretório
        projects_dir = Path(projects_dir)
        projects = [
            str(d) for d in projects_dir.iterdir()
            if d.is_dir() and (d / "input").exists()
        ]
    
    if not projects:
        print("❌ Nenhum projeto encontrado")
        return False
    
    print(f"\n{'='*60}")
    print(f"🎬 Processamento em Batch - Lia Project")
    print(f"{'='*60}")
    print(f"📊 Total: {len(projects)} projetos")
    if dry_run:
        print(f"🔍 MODO DRY RUN (sem executar)")
    print(f"{'='*60}")
    
    successful = 0
    failed = 0
    
    for i, project in enumerate(projects, 1):
        print(f"\n[{i}/{len(projects)}] Processando...")
        
        try:
            if process_single_video(project, dry_run=dry_run):
                successful += 1
            else:
                failed += 1
        except Exception as e:
            print(f"❌ Erro: {e}")
            failed += 1
    
    # Resumo
    print(f"\n{'='*60}")
    print(f"📊 Resultado Final")
    print(f"{'='*60}")
    print(f"✅ Sucesso: {successful}")
    print(f"❌ Falhas: {failed}")
    print(f"⏱️ Data: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}\n")
    
    return failed == 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Processa múltiplos vídeos em batch"
    )
    
    input_group = parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument(
        "--projects-dir",
        help="Diretório com projetos"
    )
    input_group.add_argument(
        "--list",
        help="Arquivo com lista de projetos"
    )
    
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Mostrar o que seria feito sem executar"
    )
    
    args = parser.parse_args()
    
    success = batch_process(
        projects_dir=args.projects_dir,
        video_list=args.list,
        dry_run=args.dry_run
    )
    
    exit(0 if success else 1)
