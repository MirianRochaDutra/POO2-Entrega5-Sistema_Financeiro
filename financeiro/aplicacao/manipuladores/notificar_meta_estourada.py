from financeiro.dominio.eventos import LancamentoRegistradoEvent


class NotificarMetaEstourada:

    def __init__(self, limite_alerta: float = 500.0) -> None:
        self.limite_alerta = limite_alerta
        self.notificacoes_enviadas: list[str] = []

    def __call__(self, evento: LancamentoRegistradoEvent) -> None:
        if evento.tipo == "debito" and evento.valor >= self.limite_alerta:
            mensagem = (
                f"[ALERTA DE META] Lançamento alto detectado: "
                f"ID {evento.id_lancamento} - {evento.descricao} (R$ {evento.valor:.2f})"
            )
            self.notificacoes_enviadas.append(mensagem)