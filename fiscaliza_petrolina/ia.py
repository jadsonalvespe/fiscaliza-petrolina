"""Resumo opcional via IA (Google Gemini), usando apenas a biblioteca padrão.

Só é usado se a variável de ambiente GEMINI_API_KEY estiver definida.
Sem chave, o programa usa o resumo extrativo local (analisador.resumir).
A chave nunca é gravada em disco nem exibida.
"""

from __future__ import annotations

import json
import os
import urllib.request

MODELO_PADRAO = "gemini-3.1-flash-lite"
URL = "https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent"

PROMPT = """Você traduz atos oficiais de Petrolina/PE para linguagem simples.
Resuma o ato abaixo em português claro, em no máximo 5 frases curtas,
para um cidadão sem formação jurídica. Diga: o que é, quem fez, para quê,
quanto custa (se houver valor) e por que isso importa para a cidade.
Não invente nada que não esteja no texto. Não exponha CPF completo.

ATO:
{texto}
"""


def resumo_com_ia(texto: str, modelo: str = MODELO_PADRAO, timeout: int = 30) -> str | None:
    """Retorna o resumo do Gemini, ou None se não houver chave ou der erro."""
    chave = os.environ.get("GEMINI_API_KEY", "").strip()
    if not chave:
        return None
    corpo = json.dumps(
        {"contents": [{"parts": [{"text": PROMPT.format(texto=texto[:8000])}]}]}
    ).encode("utf-8")
    requisicao = urllib.request.Request(
        URL.format(modelo=modelo),
        data=corpo,
        headers={"Content-Type": "application/json", "x-goog-api-key": chave},
        method="POST",
    )
    try:
        with urllib.request.urlopen(requisicao, timeout=timeout) as resposta:
            dados = json.loads(resposta.read().decode("utf-8"))
        partes = dados["candidates"][0]["content"]["parts"]
        return "".join(p.get("text", "") for p in partes).strip() or None
    except Exception:
        return None
