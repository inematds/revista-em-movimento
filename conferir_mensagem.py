#!/usr/bin/env python3
"""Valida o registro da revisão humana e libera uma cópia do MP4 aprovado."""

import argparse
import hashlib
import json
import os
import re
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from motor import unique

PERGUNTAS = {
    "gancho": "Nos primeiros 5 segundos sem som, que problema você espera ver resolvido e o que está em jogo?",
    "mensagem": "Depois de assistir, o que o filme te fez entender, em uma frase sua?",
    "causa": "Por que o desfecho aconteceu? Conte a sequência de causa e efeito.",
    "desfecho": "O que, no final, respondeu à pergunta do começo? Aponte a cena.",
}


def sha256(arquivo):
    checksum = hashlib.sha256()
    with arquivo.open("rb") as stream:
        for bloco in iter(lambda: stream.read(1024 * 1024), b""):
            checksum.update(bloco)
    return checksum.hexdigest()


def tem_texto(valor):
    return isinstance(valor, str) and bool(valor.strip())


def nova_revisao(video, ficha):
    if video.suffix.lower() != ".mp4" or video.stat().st_size == 0:
        raise ValueError("indique o MP4 da versão inteira")
    sonda = subprocess.run(
        ["ffprobe", "-v", "error", "-protocol_whitelist", "file,pipe",
         "-format_whitelist", "mov",
         "-show_entries", "stream=codec_type", "-of", "csv=p=0", str(video.resolve())],
        capture_output=True, text=True, timeout=15,
    )
    if sonda.returncode or not {"video", "audio"}.issubset(sonda.stdout.splitlines()):
        raise ValueError("o MP4 de revisão precisa ter faixas de vídeo e áudio legíveis")
    audio = subprocess.run(
        ["ffmpeg", "-nostdin", "-hide_banner", "-protocol_whitelist", "file,pipe",
         "-format_whitelist", "mov", "-i", str(video.resolve()), "-map", "0:a:0",
         "-af", "volumedetect", "-f", "null", "-"],
        capture_output=True, text=True, timeout=40,
    )
    pico = re.search(r"max_volume:\s+(-?\d+(?:\.\d+)?) dB", audio.stderr)
    if audio.returncode or pico is None or float(pico[1]) < -75:
        raise ValueError("o MP4 de revisão não tem sinal de áudio audível")
    ficha_bytes = ficha.read_bytes()
    intencao = json.loads(ficha_bytes, object_pairs_hook=unique)
    if not isinstance(intencao, dict):
        raise ValueError("a ficha precisa ser um objeto JSON")
    faltam = [id_ for id_ in PERGUNTAS if not tem_texto(intencao.get(id_))]
    if faltam:
        raise ValueError(f"preencha na ficha: {', '.join(faltam)}")
    return {
        "sha256_video": sha256(video),
        "sha256_ficha": hashlib.sha256(ficha_bytes).hexdigest(),
        "revisor": "",
        "responsavel_pela_conferencia": "",
        "assistiu_sem_ver_a_ficha": False,
        "respostas": {
            id_: {
                "pergunta": pergunta,
                "resposta": "",
                "evidencia_no_video": "",
                "corresponde_a_ficha": False,
            }
            for id_, pergunta in PERGUNTAS.items()
        },
    }


def defeitos(revisao, atual):
    if not isinstance(revisao, dict):
        return ["a revisão precisa ser um objeto JSON"]
    erros = []
    if revisao.keys() != atual.keys():
        erros.append("use os campos do formulário gerado por --preparar")
    for campo, nome in (("sha256_video", "o MP4"), ("sha256_ficha", "a ficha")):
        if revisao.get(campo) != atual[campo]:
            erros.append(f"{nome} mudou desde a preparação da revisão")
    revisor = revisao.get("revisor")
    conferente = revisao.get("responsavel_pela_conferencia")
    if not tem_texto(revisor) or not tem_texto(conferente):
        erros.append("identifique quem assistiu e quem conferiu as respostas")
    elif revisor.strip().casefold() == conferente.strip().casefold():
        erros.append("a pessoa que assiste e a que confere devem ser distintas")
    if revisao.get("assistiu_sem_ver_a_ficha") is not True:
        erros.append("a pessoa precisa assistir ao MP4 sem ver a ficha")
    respostas = revisao.get("respostas")
    if not isinstance(respostas, dict):
        return erros + ["faltam respostas do revisor"]
    if respostas.keys() != PERGUNTAS.keys():
        erros.append("responda às quatro perguntas do formulário")
    for id_, pergunta in PERGUNTAS.items():
        item = respostas.get(id_)
        if not isinstance(item, dict) or item.keys() != atual["respostas"][id_].keys() or item.get("pergunta") != pergunta:
            erros.append(f"{id_}: falta a resposta à pergunta fixa")
            continue
        if not tem_texto(item.get("resposta")) or not tem_texto(item.get("evidencia_no_video")):
            erros.append(f"{id_}: registre a resposta e o instante, a imagem ou a fala em que se apoia")
        if item.get("corresponde_a_ficha") is not True:
            erros.append(f"{id_}: a compreensão ainda não foi confirmada")
    return erros


def copiar_aprovado(video, destino, hash_aprovado):
    if destino.suffix.lower() != ".mp4":
        raise ValueError("a saída aprovada precisa terminar em .mp4")
    destino.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destino.parent) as temporario:
        copia = Path(temporario) / destino.name
        shutil.copyfile(video, copia)
        if sha256(copia) != hash_aprovado:
            raise ValueError("o MP4 mudou durante a cópia")
        try:
            os.link(copia, destino)
        except FileExistsError:
            raise ValueError(f"{destino} já existe. Use um caminho com o número da nova versão.") from None


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("video", type=Path)
    cli.add_argument("ficha", type=Path)
    cli.add_argument("revisao", type=Path, nargs="?")
    modos = cli.add_mutually_exclusive_group()
    modos.add_argument("--preparar", action="store_true", help="imprime o formulário inicial")
    modos.add_argument("--liberar", type=Path, metavar="MP4", help="copia a versão aprovada")
    args = cli.parse_args()
    if bool(args.revisao) == args.preparar:
        cli.error("use --preparar ou informe o arquivo JSON da revisão")

    try:
        atual = nova_revisao(args.video, args.ficha)
        if args.preparar:
            print(json.dumps(atual, ensure_ascii=False, indent=2))
            return 0
        revisao = json.loads(args.revisao.read_text(encoding="utf-8"), object_pairs_hook=unique)
        erros = defeitos(revisao, atual)
        if erros:
            for erro in erros:
                print(f"Bloqueado: {erro}", file=sys.stderr)
            return 1
        if args.liberar:
            copiar_aprovado(args.video, args.liberar, atual["sha256_video"])
    except (OSError, ValueError, subprocess.TimeoutExpired) as erro:
        print(f"Bloqueado: {erro}", file=sys.stderr)
        return 1

    resultado = f" · {args.liberar}" if args.liberar else ""
    print(f"Revisão de compreensão aprovada para este MP4{resultado}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
