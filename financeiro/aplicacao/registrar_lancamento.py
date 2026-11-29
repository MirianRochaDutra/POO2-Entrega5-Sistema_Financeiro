from datetime import date

from financeiro.aplicacao.barramento_eventos import BarramentoEventos
from financeiro.dominio.categoria import Categoria
from financeiro.dominio.eventos import LancamentoRegistradoEvent
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.repositorio_lancamento import RepositorioLancamento


class RegistrarLancamento:

    def __init__(
        self,
        repositorio: RepositorioLancamento,
        barramento: BarramentoEventos | None = None,
    ) -> None:
        self._repositorio = repositorio
        self._barramento = barramento

    def executar(
        self,
        descricao: str,
        valor: float,
        data: date,
        categoria_nome: str,
        tipo: str,
    ) -> Lancamento:
        categoria = Categoria(categoria_nome)
        lancamento = Lancamento(descricao, valor, data, categoria, tipo)
        self._repositorio.adicionar(lancamento)

        if self._barramento and lancamento.id is not None:
            evento = LancamentoRegistradoEvent(
                id_lancamento=lancamento.id,
                descricao=lancamento.descricao,
                valor=lancamento.valor,
                data=lancamento.data,
                categoria=lancamento.categoria.nome,
                tipo=lancamento.tipo,
            )
            self._barramento.publicar(evento)

        return lancamento