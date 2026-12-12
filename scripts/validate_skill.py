#!/usr/bin/env python3
"""Valida a estrutura da skill e gera o pacote de distribuição para a Agensi."""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
PACKAGE_FILES = (
    "SKILL.md",
    "docs/GUIA-DE-USO.md",
    "templates/registro-nao-conformidade.md",
    "templates/plano-auditoria.md",
    "templates/matriz-riscos-processo.md",
    "templates/catalogo-indicadores.md",
    "examples/caso-didatico-nao-conformidade.md",
)
LOCAL_LINK = re.compile(r'!?\[[^\]]*\]\(([^)]+)\)')
HTML_LOCAL_ATTR = re.compile(r"""(?:href|src)\s*=\s*["']([^"']+)["']""", re.IGNORECASE)


def fail(message: str) -> None:
    print(f"ERRO: {message}", file=sys.stderr)
    raise SystemExit(1)


def validate_frontmatter(skill_text: str) -> None:
    if not skill_text.startswith("---\n"):
        fail("SKILL.md deve iniciar com frontmatter YAML.")
    parts = skill_text.split("---", 2)
    if len(parts) != 3:
        fail("Frontmatter YAML não foi fechado corretamente.")
    frontmatter = parts[1]
    for key in ("name", "description"):
        if not re.search(rf"(?m)^{re.escape(key)}:\s*\S", frontmatter):
            fail(f"Campo obrigatório ausente ou vazio no frontmatter: {key}")
    if not re.search(r"(?m)^name:\s*[a-z0-9][a-z0-9-]*\s*$", frontmatter):
        fail("O campo name deve usar minúsculas, números e hífens.")


def validate_local_links() -> int:
    checked = 0
    markdown_files = [ROOT / "README.md", ROOT / "SKILL.md"]
    for folder in ("docs", "templates", "examples"):
        markdown_files.extend((ROOT / folder).rglob("*.md"))
    for file_path in markdown_files:
        if not file_path.exists():
            continue
        source_text = file_path.read_text(encoding="utf-8")
        targets = LOCAL_LINK.findall(source_text) + HTML_LOCAL_ATTR.findall(source_text)
        for target in targets:
            target = target.strip().split()[0].strip("<>")
            if not target or target.startswith(("http://", "https://", "mailto:", "#", "data:")):
                continue
            relative = target.split("#", 1)[0].split("?", 1)[0]
            if not relative:
                continue
            checked += 1
            resolved = (file_path.parent / relative).resolve()
            if ROOT.resolve() not in resolved.parents and resolved != ROOT.resolve():
                fail(f"Link local sai do repositório: {file_path.relative_to(ROOT)} -> {target}")
            if not resolved.exists():
                fail(f"Link local inexistente: {file_path.relative_to(ROOT)} -> {target}")
    return checked


def build_package(output: Path) -> None:
    missing = [name for name in PACKAGE_FILES if not (ROOT / name).is_file()]
    if missing:
        fail("Arquivos necessários ausentes: " + ", ".join(missing))
    validate_frontmatter((ROOT / "SKILL.md").read_text(encoding="utf-8"))
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name in PACKAGE_FILES:
            path = PurePosixPath(name)
            if path.is_absolute() or ".." in path.parts:
                fail(f"Caminho inseguro no pacote: {name}")
            archive.write(ROOT / name, arcname=name)
    with zipfile.ZipFile(output, "r") as archive:
        if archive.testzip():
            fail("Falha de integridade no ZIP.")
        if set(archive.namelist()) != set(PACKAGE_FILES):
            fail("Conteúdo do ZIP diverge da lista de distribuição.")
        validate_frontmatter(archive.read("SKILL.md").decode("utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="dist/industrial-quality-governance-4.0-agensi.zip")
    args = parser.parse_args()
    validate_frontmatter((ROOT / "SKILL.md").read_text(encoding="utf-8"))
    links = validate_local_links()
    output = (ROOT / args.output).resolve()
    build_package(output)
    print("VALIDAÇÃO CONCLUÍDA")
    print(f"Links locais verificados: {links}")
    print(f"Arquivos no pacote: {len(PACKAGE_FILES)}")
    print(f"ZIP: {output}")
    print(f"Tamanho: {output.stat().st_size} bytes")


if __name__ == "__main__":
    main()
