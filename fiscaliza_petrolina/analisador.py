"""Extração de informações de atos oficiais e resumo em linguagem simples.

Somente biblioteca padrão. Nenhuma dependência obrigatória.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

# ---------------------------------------------------------------------------
# Padrões
# ---------------------------------------------------------------------------

RE_VALOR = re.compile(r"R\$\s?([\d.]+,\d{2})")
RE_DATA = re.compile(r"\b(\d{2}/\d{2}/\d{4})\b")
RE_CNPJ = re.compile(r"\b(\d{2})\.(\d{3})\.(\d{3})/(\d{4})-(\d{2})\b")
RE_CPF = re.compile(r"\b(\d{3})\.(\d{3})\.(\d{3})-(\d{2})\b")

ORGAOS_CONHECIDOS = [
    "Prefeitura Municipal de Petrolina",
    "Prefeitura de Petrolina",
    "Câmara Municipal de Petrolina",
    "Câmara de Vereadores de Petrolina",
    "Secretaria Municipal de Saúde",
    "Secretaria Municipal de Educação",
    "Secretaria de Saúde",
    "Secretaria de Educação",
    "Secretaria de Infraestrutura",
    "Secretaria de Fazenda",
    "Fundo Municipal de Saúde",
    "Fundo Municipal de Educação",
    "AMMPLA",
    "Autarquia Municipal de Mobilidade",
    "Instituto de Gestão Previdenciária",
    "IGEPREV",
]

TIPOS_DE_ATO = {
    "licitação": ["licitação", "pregão", "dispensa de licitação", "inexigibilidade",
                  "edital", "tomada de preços", "concorrência"],
    "contrato": ["contrato", "termo aditivo", "ata de registro de preços", "convênio"],
    "nomeação": ["nomeia", "nomear", "nomeação", "exonera", "exonerar", "exoneração",
                 "portaria de nomeação", "designa", "designar", "designação",
                 "cargo em comissão"],
    "despesa": ["empenho", "liquidação", "pagamento", "ordem de pagamento", "despesa"],
    "lei/decreto": ["lei municipal", "decreto", "lei nº", "lei n.º", "lei complementar"],
}


@dataclass
class AtoAnalisado:
    tipo: str = "ato administrativo"
    orgaos: list[str] = field(default_factory=list)
    valores: list[float] = field(default_factory=list)
    datas: list[str] = field(default_factory=list)
    cnpjs_mascarados: list[str] = field(default_factory=list)
    cpfs_mascarados: list[str] = field(default_factory=list)
    empresas: list[str] = field(default_factory=list)
    objeto: str = ""

    @property
    def valor_total(self) -> float:
        return sum(self.valores)


def _valor_para_float(texto: str) -> float:
    return float(texto.replace(".", "").replace(",", "."))


def formatar_reais(valor: float) -> str:
    """1234567.89 -> 'R$ 1.234.567,89'"""
    inteiro, _, centavos = f"{valor:,.2f}".partition(".")
    return f"R$ {inteiro.replace(',', '.')},{centavos}"


def mascarar_cnpj(m: re.Match) -> str:
    """12.345.678/0001-90 -> 12.***.***/0001-** (mantém só a raiz visível)."""
    return f"{m.group(1)}.***.***/{m.group(4)}-**"


def mascarar_cpf(m: re.Match) -> str:
    """123.456.789-00 -> ***.456.789-** (nunca expõe CPF completo)."""
    return f"***.{m.group(2)}.{m.group(3)}-**"


def mascarar_documentos(texto: str) -> str:
    """Mascara qualquer CPF/CNPJ completo dentro de um texto livre."""
    texto = RE_CNPJ.sub(mascarar_cnpj, texto)
    return RE_CPF.sub(mascarar_cpf, texto)


def detectar_tipo(texto: str) -> str:
    baixo = texto.lower()
    melhor, melhor_pontos = "ato administrativo", 0
    for tipo, palavras in TIPOS_DE_ATO.items():
        pontos = sum(baixo.count(p) for p in palavras)
        if pontos > melhor_pontos:
            melhor, melhor_pontos = tipo, pontos
    return melhor


def detectar_orgaos(texto: str) -> list[str]:
    encontrados = []
    for orgao in ORGAOS_CONHECIDOS:
        if orgao.lower() in texto.lower() and orgao not in encontrados:
            encontrados.append(orgao)
    return encontrados


def detectar_empresas(texto: str) -> list[str]:
    """Heurística simples: nomes em caixa alta seguidos de LTDA/S.A./EIRELI/ME/EPP."""
    padrao = re.compile(
        r"\b([A-ZÀ-Ú0-9][A-ZÀ-Ú0-9 &.\-]{2,}?\s(?:LTDA|S\.A\.|S/A|EIRELI|ME|EPP))\b"
    )
    empresas: list[str] = []
    for nome in padrao.findall(texto):
        nome = " ".join(nome.split()).strip(" .-")
        if nome and nome not in empresas and len(nome) > 5:
            empresas.append(nome.title().replace("Ltda", "LTDA").replace("S.a.", "S.A."))
    return empresas


def extrair_objeto(texto: str) -> str:
    """Procura 'Objeto:' ou a primeira frase longa do ato."""
    m = re.search(r"objeto\s*[:\-]\s*(.+)", texto, flags=re.IGNORECASE)
    if m:
        objeto = m.group(1).strip()[:300].rstrip(".")
        return objeto + "."
    frases = re.split(r"(?<=[.;])\s+", " ".join(texto.split()))
    for frase in frases:
        if len(frase) >= 60 and "exemplo fictício" not in frase.lower():
            frase = frase[:300].strip()
            return frase if frase.endswith(".") else frase + "."
    return ""


def analisar(texto: str) -> AtoAnalisado:
    """Analisa o texto de um ato oficial e devolve os dados estruturados."""
    texto = texto.strip()
    ato = AtoAnalisado()
    ato.tipo = detectar_tipo(texto)
    ato.orgaos = detectar_orgaos(texto)
    ato.valores = [_valor_para_float(v) for v in RE_VALOR.findall(texto)]
    ato.datas = list(dict.fromkeys(RE_DATA.findall(texto)))
    ato.cnpjs_mascarados = list(dict.fromkeys(mascarar_cnpj(m) for m in RE_CNPJ.finditer(texto)))
    ato.cpfs_mascarados = list(dict.fromkeys(mascarar_cpf(m) for m in RE_CPF.finditer(texto)))
    ato.empresas = detectar_empresas(texto)
    ato.objeto = mascarar_documentos(extrair_objeto(texto))
    return ato


ROTULOS_TIPO = {
    "licitação": "uma licitação (processo de compra/contratação pelo poder público)",
    "contrato": "um contrato (acordo firmado pelo poder público)",
    "nomeação": "uma nomeação/exoneração (mudança de pessoa em cargo público)",
    "despesa": "uma despesa (pagamento ou compromisso de pagamento)",
    "lei/decreto": "uma lei ou decreto (regra nova criada pelo poder público)",
    "ato administrativo": "um ato administrativo",
}


def resumir(ato: AtoAnalisado) -> str:
    """Gera o resumo em linguagem simples, sem precisar de IA nem internet."""
    linhas = []
    orgao = ato.orgaos[0] if ato.orgaos else "um órgão público de Petrolina/PE"
    linhas.append(f"📄 O que é: {ROTULOS_TIPO.get(ato.tipo, ato.tipo)} de {orgao}.")

    if ato.objeto:
        linhas.append(f"🎯 Para quê: {ato.objeto}")

    if ato.valores:
        if len(ato.valores) == 1:
            linhas.append(f"💰 Valor envolvido: {formatar_reais(ato.valores[0])}.")
        else:
            lista = ", ".join(formatar_reais(v) for v in ato.valores)
            linhas.append(
                f"💰 Valores citados: {lista} (total de {formatar_reais(ato.valor_total)})."
            )
    else:
        linhas.append("💰 Valor envolvido: nenhum valor em R$ foi citado no texto.")

    if ato.empresas:
        linhas.append(f"🏢 Empresa(s) citada(s): {', '.join(ato.empresas)}.")
    if ato.cnpjs_mascarados:
        linhas.append(f"🔎 CNPJ(s) no ato (mascarado): {', '.join(ato.cnpjs_mascarados)}.")
    if ato.cpfs_mascarados:
        linhas.append(f"🔒 CPF(s) no ato (mascarado por privacidade): {', '.join(ato.cpfs_mascarados)}.")
    if ato.datas:
        linhas.append(f"📅 Data(s) citada(s): {', '.join(ato.datas)}.")

    linhas.append(
        "👉 Em resumo: confira se o valor e o objeto fazem sentido para a cidade "
        "e, em caso de dúvida, peça esclarecimento ao órgão pelo Portal da Transparência "
        "ou pela Lei de Acesso à Informação (LAI)."
    )
    return "\n".join(linhas)
