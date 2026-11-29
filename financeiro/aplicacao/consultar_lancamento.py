from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.repositorio_lancamento import RepositorioLancamento


class ConsultarLancamento:

    def __init__(self, repositorio: RepositorioLancamento) -> None:
        self._repositorio = repositorio

    def por_id(self, id: int) -> Lancamento:
        return self._repositorio.obter(id)

    def listar_todos(self) -> list[Lancamento]:
        return self._repositorio.listar()