import sqlite3
from datetime import date

from financeiro.dominio.categoria import Categoria
from financeiro.dominio.lancamento import Lancamento
from financeiro.infraestrutura.esquema_sqlite import criar_esquema
from financeiro.infraestrutura.repositorio_lancamento_sqlite import (
    RepositorioLancamentoSQLite,
)


class TestPersistenciaSQLite:

    def test_dados_sobrevivem_ao_reinicio(self, tmp_path) -> None:
        db_path = str(tmp_path / "teste.db")

        con1 = sqlite3.connect(db_path)
        criar_esquema(con1)
        repo1 = RepositorioLancamentoSQLite(con1)
        l = Lancamento("Luz", 150.0, date(2026, 8, 1), Categoria("Casa"), "debito")
        repo1.adicionar(l)
        id_salvo = l.id
        con1.close()

        con2 = sqlite3.connect(db_path)
        repo2 = RepositorioLancamentoSQLite(con2)
        relido = repo2.obter(id_salvo)
        assert relido.descricao == "Luz"
        assert relido.valor == 150.0
        con2.close()
        