from datetime import date

from financeiro.aplicacao.gerar_relatorio_mensal import GerarRelatorioMensal
from financeiro.aplicacao.registrar_lancamento import RegistrarLancamento
from financeiro.dominio.exportador_relatorio import ExportadorCSV
from financeiro.infraestrutura.repositorio_lancamento_memoria import (
    RepositorioLancamentoMemoria,
)


class TestCasosDeUso:

    def setup_method(self) -> None:
        self.repo = RepositorioLancamentoMemoria()

    def test_registrar_lancamento(self) -> None:
        caso = RegistrarLancamento(self.repo)
        l = caso.executar("Feira", 80.0, date(2026, 8, 10), "Alimentação", "debito")
        assert l.id is not None
        assert len(self.repo.listar()) == 1

    def test_gerar_relatorio(self) -> None:
        reg = RegistrarLancamento(self.repo)
        reg.executar("Feira", 80.0, date(2026, 8, 10), "Alimentação", "debito")
        rel_caso = GerarRelatorioMensal(self.repo, ExportadorCSV())
        res = rel_caso.executar(date(2026, 8, 1), date(2026, 8, 31))
        assert "Total de débitos: 80.0" in res