#!/usr/bin/env python3
"""Empacota as Fabric Skills oficiais em .zip para upload no Claude (web e Desktop).

As skills do repositório microsoft/skills-for-fabric apontam para arquivos
compartilhados em ../../common/. O upload no Claude aceita uma pasta por skill,
então este script copia esses arquivos para dentro de cada skill e ajusta os
caminhos antes de compactar.

Uso:
    git clone --depth 1 https://github.com/microsoft/skills-for-fabric
    python scripts/empacotar_skills.py skills-for-fabric
    python scripts/empacotar_skills.py skills-for-fabric e2e-medallion-architecture fabriciq

Os arquivos saem em dist/skills/<nome>.zip.
"""
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

REF = re.compile(r"\.\./\.\./common/([A-Za-z0-9_.\-/]+\.md)")


def empacotar(origem: Path, nome: str, destino: Path) -> Path:
    pasta = origem / "skills" / nome
    if not (pasta / "SKILL.md").exists():
        raise SystemExit(f"Skill não encontrada: {pasta}")
    with tempfile.TemporaryDirectory() as tmp:
        alvo = Path(tmp) / nome
        shutil.copytree(pasta, alvo)
        pendentes = [p for p in alvo.rglob("*.md")]
        vistos = set()
        while pendentes:
            arq = pendentes.pop()
            texto = arq.read_text(encoding="utf-8")
            for ref in REF.findall(texto):
                if ref in vistos:
                    continue
                vistos.add(ref)
                fonte = origem / "common" / ref
                if fonte.exists():
                    copia = alvo / "common" / ref
                    copia.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(fonte, copia)
                    pendentes.append(copia)
            # caminho relativo à raiz da skill: SKILL.md -> common/X; common/A.md -> X (mesma pasta)
            prefixo = "" if arq.parent.name == "common" else "common/"
            arq.write_text(REF.sub(lambda m: prefixo + m.group(1), texto), encoding="utf-8")
        destino.mkdir(parents=True, exist_ok=True)
        zip_path = destino / f"{nome}.zip"
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(alvo.rglob("*")):
                if f.is_file():
                    z.write(f, f.relative_to(Path(tmp)).as_posix())
    return zip_path


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    origem = Path(sys.argv[1]).resolve()
    nomes = sys.argv[2:] or sorted(p.name for p in (origem / "skills").iterdir() if (p / "SKILL.md").exists())
    destino = Path("dist/skills")
    for nome in nomes:
        print("ok ", empacotar(origem, nome, destino))


if __name__ == "__main__":
    main()
