import unittest
from pathlib import Path

from fiscaliza_petrolina.analisador import analisar, formatar_reais, resumir

EXEMPLOS = Path(__file__).parent.parent / "examples"


class TestAnalisador(unittest.TestCase):
    def test_contrato_exemplo(self):
        texto = (EXEMPLOS / "contrato-exemplo.txt").read_text(encoding="utf-8")
        ato = analisar(texto)
        self.assertEqual(ato.tipo, "contrato")
        self.assertIn("Prefeitura Municipal de Petrolina", ato.orgaos)
        self.assertEqual(ato.valores, [1250000.00])
        self.assertEqual(ato.cnpjs_mascarados, ["12.***.***/0001-**"])
        self.assertTrue(any("Vale Farma" in e for e in ato.empresas))
        self.assertIn("medicamentos", ato.objeto)
        self.assertIn("01/02/2026", ato.datas)

    def test_nomeacao_mascara_cpf(self):
        texto = (EXEMPLOS / "nomeacao-exemplo.txt").read_text(encoding="utf-8")
        ato = analisar(texto)
        self.assertEqual(ato.tipo, "nomeação")
        self.assertEqual(ato.cpfs_mascarados, ["***.456.789-**"])
        resumo = resumir(ato)
        self.assertNotIn("123.456.789-00", resumo)  # CPF completo nunca aparece

    def test_licitacao_exemplo(self):
        texto = (EXEMPLOS / "licitacao-exemplo.txt").read_text(encoding="utf-8")
        ato = analisar(texto)
        self.assertEqual(ato.tipo, "licitação")
        self.assertEqual(ato.valor_total, 3800000.00)

    def test_valores_multiplos_e_total(self):
        ato = analisar("Empenho de R$ 1.000,50 e pagamento de R$ 2.000,25.")
        self.assertEqual(ato.valores, [1000.50, 2000.25])
        self.assertAlmostEqual(ato.valor_total, 3000.75)

    def test_texto_sem_valor(self):
        ato = analisar("Decreto que regulamenta o horário de funcionamento.")
        self.assertEqual(ato.valores, [])
        self.assertIn("nenhum valor", resumir(ato))

    def test_formatar_reais(self):
        self.assertEqual(formatar_reais(1250000.0), "R$ 1.250.000,00")
        self.assertEqual(formatar_reais(0.5), "R$ 0,50")


if __name__ == "__main__":
    unittest.main()
