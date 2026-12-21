import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from fiscaliza_petrolina.cli import main

EXEMPLOS = Path(__file__).parent.parent / "examples"


def rodar(args):
    saida, erro = io.StringIO(), io.StringIO()
    with redirect_stdout(saida), redirect_stderr(erro):
        codigo = main(args)
    return codigo, saida.getvalue(), erro.getvalue()


class TestCli(unittest.TestCase):
    def test_arquivo_exemplo(self):
        codigo, saida, _ = rodar([str(EXEMPLOS / "contrato-exemplo.txt")])
        self.assertEqual(codigo, 0)
        self.assertIn("FISCALIZA PETROLINA", saida)
        self.assertIn("R$ 1.250.000,00", saida)

    def test_texto_direto(self):
        codigo, saida, _ = rodar(
            ["--texto", "A Prefeitura de Petrolina pagou R$ 50.000,00 de empenho."]
        )
        self.assertEqual(codigo, 0)
        self.assertIn("R$ 50.000,00", saida)

    def test_json(self):
        codigo, saida, _ = rodar([str(EXEMPLOS / "licitacao-exemplo.txt"), "--json"])
        self.assertEqual(codigo, 0)
        dados = json.loads(saida)
        self.assertEqual(dados["tipo"], "licitação")
        self.assertEqual(dados["valor_total"], 3800000.00)

    def test_sem_texto_retorna_erro(self):
        codigo, _, erro = rodar(["--texto", "   "])
        self.assertEqual(codigo, 2)
        self.assertIn("Nenhum texto", erro)


if __name__ == "__main__":
    unittest.main()
