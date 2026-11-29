import pytest

from financeiro.dominio.criador_leitor import CriadorLeitor
from financeiro.dominio.leitor import LeitorCSV, LeitorJSON


class TestCriadorLeitor:

    def test_criar_leitor_csv(self) -> None:
        criador = CriadorLeitor()
        assert isinstance(criador.criar(".csv"), LeitorCSV)

    def test_criar_leitor_json(self) -> None:
        criador = CriadorLeitor()
        assert isinstance(criador.criar(".json"), LeitorJSON)

    def test_extensao_invalida(self) -> None:
        criador = CriadorLeitor()
        with pytest.raises(ValueError):
            criador.criar(".txt")