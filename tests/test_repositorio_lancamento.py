from datetime import date

import pytest

from financeiro.dominio.categoria import Categoria
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.repositorio_lancamento import LancamentoNaoEncontradoError


class TestRepositorioLancamentoContrato:

    def setup_method(self) -> None:
        self.cat = Categoria("Alimentação")
        self.l = Lancamento("Mercado", 250.0, date(2026, 8, 10), self.cat, "debito")

    def test_adicionar_e_obter(self, repositorio_lancamento) -> None:
        repositorio_lancamento.adicionar(self.l)
        assert self.l.id is not None
        obtido = repositorio_lancamento.obter(self.l.id)
        assert obtido.descricao == "Mercado"

    def test_obter_inexistente_gera_erro(self, repositorio_lancamento) -> None:
        with pytest.raises(LancamentoNaoEncontradoError):
            repositorio_lancamento.obter(999)

    def test_listar(self, repositorio_lancamento) -> None:
        repositorio_lancamento.adicionar(self.l)
        assert len(repositorio_lancamento.listar()) == 1

    def test_atualizar(self, repositorio_lancamento) -> None:
        repositorio_lancamento.adicionar(self.l)
        self.l.valor = 300.0
        repositorio_lancamento.atualizar(self.l)
        assert repositorio_lancamento.obter(self.l.id).valor == 300.0