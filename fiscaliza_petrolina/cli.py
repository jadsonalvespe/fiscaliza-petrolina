"""Interface de linha de comando do Fiscaliza Petrolina."""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

from . import __version__
from .analisador import analisar, resumir
from .ia import resumo_com_ia


def montar_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="fiscaliza-petrolina",
        description=(
            "Traduz atos oficiais de Petrolina/PE (Diário Oficial, Câmara, Prefeitura) "
            "para linguagem simples."
        ),
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument(
        "arquivo",
        nargs="?",
        help="arquivo .txt com o texto do ato oficial (omitir para ler da entrada padrão)",
    )
    parser.add_argument(
        "-t", "--texto", help="texto do ato oficial passado direto na linha de comando"
    )
    parser.add_argument(
        "--json", action="store_true", help="mostra os dados extraídos em JSON"
    )
    parser.add_argument(
        "--ia",
        action="store_true",
        help="tenta resumir com IA (Gemini), se GEMINI_API_KEY estiver definida; "
        "sem chave, usa o resumo local",
    )
    return parser


def ler_texto(args: argparse.Namespace) -> str:
    if args.texto:
        return args.texto
    if args.arquivo:
        return Path(args.arquivo).read_text(encoding="utf-8")
    if not sys.stdin.isatty():
        return sys.stdin.read()
    return ""


def main(argv: list[str] | None = None) -> int:
    args = montar_parser().parse_args(argv)
    texto = ler_texto(args).strip()
    if not texto:
        print(
            "Nenhum texto recebido. Passe um arquivo, use --texto \"...\" "
            "ou envie o ato pela entrada padrão.\n"
            "Exemplo: python -m fiscaliza_petrolina examples/contrato-exemplo.txt",
            file=sys.stderr,
        )
        return 2

    ato = analisar(texto)

    if args.json:
        dados = asdict(ato)
        dados["valor_total"] = ato.valor_total
        print(json.dumps(dados, ensure_ascii=False, indent=2))
        return 0

    print("🏛️  FISCALIZA PETROLINA — ato oficial em linguagem simples\n")
    print(resumir(ato))

    if args.ia:
        resumo_ia = resumo_com_ia(texto)
        print()
        if resumo_ia:
            print("🤖 Resumo com IA (Gemini):")
            print(resumo_ia)
        else:
            print(
                "🤖 IA não usada: defina a variável GEMINI_API_KEY para ativar "
                "o resumo com Gemini. O resumo acima foi gerado localmente, sem internet."
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
