from datetime import date

from financeiro.dominio.categoria import Categoria
from financeiro.dominio.exportador_relatorio import ExportadorCSV, ExportadorHTML
from financeiro.dominio.extrato import Extrato
from financeiro.dominio.fechamento import Fechamento
from financeiro.dominio.lancamento import Lancamento


class TestExportadorRelatorio:

    def setup_method(self) -> None:
        cat = Categoria("Geral")
        l = Lancamento("Teste", 100.0, date(2026, 8, 10), cat, "debito")
        f = Fechamento(date(2026, 8, 1), date(2026, 8, 31), [l])
        self.extrato = Extrato(date(2026, 8, 1), date(2026, 8, 31), [f])

    def test_exportar_csv(self) -> None:
        exp = ExportadorCSV()
        res = exp.exportar(self.extrato)
        assert "Relatório Financeiro" in res
        assert "Total de débitos: 100.0" in res

    def test_exportar_html(self) -> None:
        exp = ExportadorHTML()
        res = exp.exportar(self.extrato)
        assert "<html>" in res
        assert "<p>Relatório Financeiro</p>" in res