from datetime import date

from financeiro.dominio.categoria import Categoria
from financeiro.dominio.importador import ImportadorBancoX
from financeiro.dominio.lancamento import Lancamento


class TestImportador:

    def test_importar_banco_x(self) -> None:
        imp = ImportadorBancoX()
        cat = Categoria("Geral")
        l = Lancamento("Teste", 50.0, date(2026, 8, 10), cat, "debito")
        res = imp.importar([l])
        assert len(res) == 1