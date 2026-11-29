from financeiro.aplicacao.registro_auditoria import RegistroAuditoria
from financeiro.dominio.eventos import LancamentoRegistradoEvent


class ManipuladorRegistrarAuditoria:

    def __init__(self, auditoria: RegistroAuditoria) -> None:
        self._auditoria = auditoria

    def __call__(self, evento: LancamentoRegistradoEvent) -> None:
        msg = (
            f"AUDITORIA: Novo lançamento registrado -> "
            f"ID:{evento.id_lancamento} | {evento.tipo.upper()} | "
            f"R$ {evento.valor:.2f} | {evento.categoria} | Data: {evento.data}"
        )
        self._auditoria.registrar(msg)