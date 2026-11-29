from financeiro.aplicacao.registro_auditoria import RegistroAuditoria


class RegistroAuditoriaEmMemoria(RegistroAuditoria):

    def __init__(self) -> None:
        self._registros: list[str] = []

    def registrar(self, mensagem: str) -> None:
        self._registros.append(mensagem)

    def obter_registros(self) -> list[str]:
        return list(self._registros)