"""Testes de scripts/perimetro_camada4.py: as normas citadas na ementa e o foco da norma nova do
BCB/CMN. As ementas são as publicadas pelo BCB."""
import os
import sys
import unittest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "scripts"))

import perimetro_camada4 as pc  # noqa: E402


class TestNormasCitadas(unittest.TestCase):
    def citadas(self, assunto):
        return pc.normas_citadas(assunto)

    def test_singular_com_data(self):
        self.assertEqual(self.citadas("Altera a Resolução CMN nº 5.004, de 24 de março de 2022, que dispõe sobre a oferta."),
                         [("resolucao-cmn", 5004)])

    def test_plural_com_data_em_cada_uma(self):
        self.assertEqual(self.citadas("Altera as Resoluções BCB ns. 352, de 23 de novembro de 2023, e 15, de 17 de "
                                      "setembro de 2020."), [("resolucao-bcb", 352), ("resolucao-bcb", 15)])

    def test_plural_com_data_no_fim(self):
        self.assertEqual(self.citadas("Altera as Instruções Normativas BCB ns. 426, 428 e 433, todas de 1º de dezembro "
                                      "de 2023, que definem 12 rubricas contábeis."),
                         [("instrucao-normativa-bcb", n) for n in (426, 428, 433)])

    def test_plural_com_data_em_barras(self):
        self.assertEqual(self.citadas("Altera dispositivos das Resoluções nºs 2.099, de 17/8/1994, e 2.122, de 30/11/1994."),
                         [("resolucao-cmn", 2099), ("resolucao-cmn", 2122)])

    def test_cartas_circulares_com_n_no_singular(self):
        self.assertEqual(self.citadas("Altera a redação das Cartas Circulares nº 3.850 e 3.853, ambas de 19 de dezembro de 2017"),
                         [("carta-circular", 3850), ("carta-circular", 3853)])

    def test_resolucao_conjunta_nao_vira_resolucao_do_cmn(self):
        self.assertEqual(self.citadas("Altera a Resolução Conjunta nº 13, de 3 de dezembro de 2024."),
                         [("resolucao-conjunta", 13)])

    def test_instrucao_normativa_sem_a_sigla(self):
        self.assertEqual(self.citadas("Altera a Instrução Normativa nº 374, de 26 de abril de 2023, que divulga prazos."),
                         [("instrucao-normativa-bcb", 374)])

    def test_duas_normas_de_tipos_diferentes_sem_repetir(self):
        self.assertEqual(self.citadas("Altera a Circular nº 3.567, de 12 de dezembro de 2011, a Resolução BCB nº 92, de 6 de "
                                      "maio de 2021, e a Circular nº 3.567."),
                         [("circular", 3567), ("resolucao-bcb", 92)])

    def test_sem_norma_citada(self):
        self.assertEqual(self.citadas("Altera normas da Seção 9 do Capítulo 2 do Manual de Crédito Rural – MCR."), [])


if __name__ == "__main__":
    unittest.main()
