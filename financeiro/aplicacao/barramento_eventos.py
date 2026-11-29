from abc import ABC, abstractmethod
from typing import Callable, Type

from financeiro.dominio.eventos import EventoDominio


class BarramentoEventos(ABC):

    @abstractmethod
    def inscrever(
        self,
        tipo_evento: Type[EventoDominio],
        manipulador: Callable[[EventoDominio], None],
    ) -> None:
        ...

    @abstractmethod
    def publicar(self, evento: EventoDominio) -> None:
        ...