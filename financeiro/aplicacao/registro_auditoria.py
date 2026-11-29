from abc import ABC, abstractmethod


class RegistroAuditoria(ABC):

    @abstractmethod
    def registrar(self, mensagem: str) -> None:
        ...

    @abstractmethod
    def obter_registros(self) -> list[str]:
        ...