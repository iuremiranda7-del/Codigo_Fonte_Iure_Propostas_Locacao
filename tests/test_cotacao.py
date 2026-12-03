from pathlib import Path
import subprocess
import sys
import unittest

from cotacao import CATALOGO, CobrancaHoraria, CobrancaPorTurno, MontadorProposta


class TestCotacao(unittest.TestCase):
    def test_catalogo_tem_tarifas_distintas(self):
        regra = CobrancaHoraria()
        for equipamento, total in (("projetor", 8400), ("caixa", 6000)):
            with self.subTest(equipamento=equipamento):
                proposta = MontadorProposta(CATALOGO[equipamento], 3, regra).gerar()
                self.assertEqual(proposta.total, total)

    def test_limite_e_arredondamento_do_turno(self):
        regra = CobrancaPorTurno()
        for horas, total in ((5, 13000), (6, 13000), (7, 26000), (12, 26000)):
            with self.subTest(horas=horas):
                proposta = MontadorProposta(CATALOGO["projetor"], horas, regra).gerar()
                self.assertEqual(proposta.total, total)

    def test_proposta_discrimina_e_soma_servicos(self):
        montador = MontadorProposta(CATALOGO["projetor"], 7, CobrancaPorTurno())
        montador.incluir_transporte()
        montador.incluir_operador()
        proposta = montador.gerar()
        self.assertEqual([linha.centavos for linha in proposta.linhas], [26000, 3500, 16800])
        self.assertEqual(proposta.total, 46300)

    def test_servico_repetido_fica_em_uma_linha(self):
        montador = MontadorProposta(CATALOGO["caixa"], 2, CobrancaHoraria())
        montador.incluir_operador()
        montador.incluir_operador()
        self.assertEqual(len(montador.gerar().linhas), 2)
        self.assertEqual(montador.gerar().total, 8800)

    def test_proposta_anterior_permanece_independente(self):
        montador = MontadorProposta(CATALOGO["caixa"], 2, CobrancaHoraria())
        antes = montador.gerar()
        montador.incluir_transporte()
        self.assertEqual(antes.total, 4000)
        self.assertEqual(montador.gerar().total, 7500)

    def test_duracao_invalida(self):
        for horas in (0, -2):
            with self.subTest(horas=horas), self.assertRaises(ValueError):
                MontadorProposta(CATALOGO["caixa"], horas, CobrancaHoraria())

    def test_console_formata_itens_e_total(self):
        caminho = Path(__file__).resolve().parents[1] / "main.py"
        resultado = subprocess.run(
            [sys.executable, str(caminho), "caixa", "hora", "3"],
            check=True, capture_output=True, text=True, encoding="utf-8",
        )
        self.assertEqual(resultado.stdout.splitlines(), ["Caixa de som: R$ 60,00", "Total: R$ 60,00"])
