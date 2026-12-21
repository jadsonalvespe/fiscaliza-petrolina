# 🏛️ Fiscaliza Petrolina

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Dependências](https://img.shields.io/badge/depend%C3%AAncias-zero-brightgreen)
![Licença](https://img.shields.io/badge/licen%C3%A7a-MIT-green)
![Status](https://img.shields.io/badge/status-em%20desenvolvimento-orange)

> **O Diário Oficial de Petrolina, traduzido para o cidadão.**
> Cole um ato oficial — contrato, licitação, nomeação, despesa — e receba em
> segundos um resumo em linguagem simples: o que é, quem fez, para quê e quanto custa.

---

## 🇧🇷 O problema

Todo dia, a Prefeitura e a Câmara de Petrolina/PE publicam atos oficiais:
contratos milionários, licitações, nomeações, pagamentos. Tudo está lá,
público por lei — mas escrito em "juridiquês", espalhado em PDFs e diários
oficiais que quase ninguém consegue ler.

Transparência que ninguém entende não é transparência de verdade.

O **Fiscaliza Petrolina** é uma ferramenta aberta e gratuita que lê o texto
de um ato oficial e devolve um resumo claro, direto, para qualquer cidadão —
sem precisar ser advogado, contador ou jornalista.

## ✨ O que ele faz

- 📄 Identifica o **tipo do ato**: licitação, contrato, nomeação, despesa, lei/decreto
- 🏢 Detecta o **órgão** (Prefeitura, Câmara, secretarias, fundos municipais)
- 💰 Extrai todos os **valores em R$** e soma o total envolvido
- 🎯 Encontra o **objeto** (para quê o dinheiro está sendo usado)
- 📅 Lista as **datas** citadas (vigência, abertura, efeitos)
- 🔎 Mostra **empresas e CNPJs mascarados** citados no ato
- 🔒 **Mascara CPFs** automaticamente — privacidade em primeiro lugar
- 🤖 Resumo opcional com **IA (Google Gemini)** quando houver chave configurada;
  **sem chave, funciona 100% offline** com resumo local
- 🐍 **Zero dependências**: só Python 3.10+, biblioteca padrão

## 🚀 Instalação

Não precisa instalar nada além do Python:

```bash
git clone https://github.com/jadsonaalvees/fiscaliza-petrolina.git
cd fiscaliza-petrolina
python -m fiscaliza_petrolina --help
```

## ▶️ Como usar

Com um arquivo de texto contendo o ato oficial:

```bash
python -m fiscaliza_petrolina examples/contrato-exemplo.txt
```

Saída:

```text
🏛️  FISCALIZA PETROLINA — ato oficial em linguagem simples

📄 O que é: um contrato (acordo firmado pelo poder público) de Prefeitura Municipal de Petrolina.
🎯 Para quê: aquisição de medicamentos para as unidades básicas de saúde do município.
💰 Valor envolvido: R$ 1.250.000,00.
🏢 Empresa(s) citada(s): Vale Farma Distribuidora LTDA.
🔎 CNPJ(s) no ato (mascarado): 12.***.***/0001-**.
📅 Data(s) citada(s): 01/02/2026, 31/01/2027, 15/01/2026.
👉 Em resumo: confira se o valor e o objeto fazem sentido para a cidade e, em caso de dúvida, peça esclarecimento ao órgão pelo Portal da Transparência ou pela Lei de Acesso à Informação (LAI).
```

> ⚠️ Os arquivos em `examples/` são **fictícios**, criados só para demonstração.

Outras formas de uso:

```bash
# Texto direto na linha de comando
python -m fiscaliza_petrolina --texto "A Prefeitura de Petrolina pagou R$ 50.000,00 de empenho."

# Dados estruturados em JSON (para usar em outros sistemas)
python -m fiscaliza_petrolina examples/licitacao-exemplo.txt --json

# Resumo com IA (opcional): defina sua chave do Gemini e use --ia
export GEMINI_API_KEY="sua-chave-aqui"   # no Windows: setx GEMINI_API_KEY sua-chave-aqui
python -m fiscaliza_petrolina examples/contrato-exemplo.txt --ia
```

Sem a chave, o `--ia` apenas avisa e mantém o resumo local — nada quebra,
nada é enviado para a internet.

## 🧪 Testes

```bash
python -m unittest discover -s tests -v
```

## 🗺️ Roadmap

- [x] Análise de texto de ato oficial (tipo, órgão, valores, datas, empresas)
- [x] Resumo em linguagem simples, offline, sem dependências
- [x] Resumo opcional com IA (Gemini)
- [ ] Leitura automática do Diário Oficial de Petrolina (coleta diária)
- [ ] Leitura de PDF de atos oficiais
- [ ] Alertas por palavra-chave (ex.: "saúde", "merenda", nome de empresa)
- [ ] Painel web público com os atos resumidos do dia
- [ ] Bot para WhatsApp/Telegram: "o que a prefeitura gastou hoje?"
- [ ] Suporte a outras cidades do Vale do São Francisco (Juazeiro/BA, Lagoa Grande/PE...)

## 🤝 Como contribuir

Contribuições são muito bem-vindas — de código, de ideias e de fiscalização!

1. Faça um *fork* do projeto
2. Crie uma branch: `git checkout -b minha-melhoria`
3. Faça suas alterações e rode os testes: `python -m unittest discover -s tests`
4. Envie um *pull request* explicando o que mudou

Achou um ato que o Fiscaliza resumiu mal? Abra uma *issue* com o texto
(sem dados pessoais) — cada exemplo real deixa a ferramenta melhor.

## ⚖️ Aviso importante

Esta ferramenta **resume e organiza** informações públicas. Ela não substitui
a leitura do ato oficial original nem constitui acusação contra qualquer
pessoa ou empresa. Valores e objetos são extraídos automaticamente do texto
e devem ser conferidos na fonte oficial antes de qualquer conclusão.

## 👤 Autor

Feito por **Jadson Alves** ([@jadsonaalvees](https://github.com/jadsonaalvees)),
administrador de Petrolina/PE, com a convicção de que dado público só é
público de verdade quando o cidadão consegue entender.

## 📜 Licença

MIT — use, copie, melhore e compartilhe. Veja [LICENSE](LICENSE).

---

## 🇺🇸 English summary

**Fiscaliza Petrolina** is an open-source Python tool that translates
official acts from Petrolina/PE, Brazil (city hall, city council, official
gazette) into plain language for citizens. Paste an act — contract, public
bid, appointment, expense — and get a clear summary: what it is, who did it,
what for, and how much it costs. It extracts amounts (R$), dates, agencies,
companies and masked tax IDs, always masking personal CPF numbers. It runs
**100% offline with zero dependencies** (Python 3.10+ standard library only),
with an optional AI summary via Google Gemini when an API key is provided.
MIT licensed. Contributions welcome!
