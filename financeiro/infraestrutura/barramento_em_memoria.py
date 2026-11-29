from collections import defaultdict
from typing import Callable, Type

from financeiro.aplicacao.barramento_eventos import BarramentoEventos
from financeiro.dominio.eventos import EventoDominio


class BarramentoEventosEmMemoria(BarramentoEventos):

    def __init__(self) -> None:
        self._manipuladores: dict[
            Type[EventoDominio], list[Callable[[EventoDominio], None]]
        ] = defaultdict(list)

    def inscrever(
        self,
        tipo_evento: Type[EventoDominio],
        manipulador: Callable[[EventoDominio], None],
    ) -> None:
        self._manipuladores[tipo_evento].append(manipulador)

    def publicar(self, evento: EventoDominio) -> None:
        tipo = type(evento)
        for manipulador in self._manipuladores[tipo]:
            try:
                manipulador(evento)
            except Exception as erro:
                print(f"[BARRAMENTO] Erro ao tratar evento {tipo.__name__}: {erro}")