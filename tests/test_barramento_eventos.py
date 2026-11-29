from datetime import date

from financeiro.dominio.eventos import LancamentoRegistradoEvent
from financeiro.infraestrutura.barramento_em_memoria import (
    BarramentoEventosEmMemoria,
)


class TestBarramentoEventos:

    def test_publicar_e_inscrever(self) -> None:
        barramento = BarramentoEventosEmMemoria()
        recebidos: list[LancamentoRegistradoEvent] = []

        def manipulador(ev):
            recebidos.append(ev)

        barramento.inscrever(LancamentoRegistradoEvent, manipulador)

        evento = LancamentoRegistradoEvent(
            id_lancamento=1,
            descricao="Mercado",
            valor=100.0,
            data=date(2026, 8, 10),
            categoria="Alimentação",
            tipo="debito",
        )
        barramento.publicar(evento)

        assert len(recebidos) == 1
        assert recebidos[0].id_lancamento == 1