from abc import ABC
from dataclasses import dataclass, field
from datetime import date, datetime


class EventoDominio(ABC):
    pass


@dataclass(frozen=True)
class LancamentoRegistradoEvent(EventoDominio):
    id_lancamento: int
    descricao: str
    valor: float
    data: date
    categoria: str
    tipo: str
    ocorrido_em: datetime = field(default_factory=datetime.now)
    