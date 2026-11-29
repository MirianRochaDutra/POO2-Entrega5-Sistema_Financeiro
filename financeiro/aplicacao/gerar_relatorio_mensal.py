from datetime import date

from financeiro.dominio.exportador_relatorio import ExportadorRelatorio
from financeiro.dominio.extrato import Extrato
from financeiro.dominio.fechamento import Fechamento
from financeiro.dominio.repositorio_lancamento import RepositorioLancamento


class GerarRelatorioMensal:

    def __init__(
        self,
        repositorio: RepositorioLancamento,
        exportador: ExportadorRelatorio,
    ) -> None:
        self._repositorio = repositorio
        self._exportador = exportador

    def executar(self, inicio: date, fim: date) -> str:
        todos = self._repositorio.listar()
        no_periodo = [l for l in todos if inicio <= l.data <= fim]
        fechamento = Fechamento(inicio, fim, no_periodo)
        extrato = Extrato(inicio, fim, [fechamento])
        return self._exportador.exportar(extrato)