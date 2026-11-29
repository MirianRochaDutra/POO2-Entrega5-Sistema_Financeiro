import pytest

from financeiro.dominio.criador_importador import CriadorImportador
from financeiro.dominio.importador import ImportadorBancoX, ImportadorBancoY


class TestCriadorImportador:

    def test_criar_banco_x(self) -> None:
        criador = CriadorImportador()
        assert isinstance(criador.criar("banco_x"), ImportadorBancoX)

    def test_criar_banco_y(self) -> None:
        criador = CriadorImportador()
        assert isinstance(criador.criar("banco_y"), ImportadorBancoY)