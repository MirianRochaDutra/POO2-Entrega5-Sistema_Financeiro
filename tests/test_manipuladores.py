from datetime import date

from financeiro.aplicacao.manipuladores.notificar_meta_estourada import (
    NotificarMetaEstourada,
)
from financeiro.aplicacao.manipuladores.registrar_auditoria import (
    ManipuladorRegistrarAuditoria,
)
from financeiro.dominio.eventos import LancamentoRegistradoEvent
from financeiro.infraestrutura.registro_auditoria_em_memoria import (
    RegistroAuditoriaEmMemoria,
)


class TestManipuladores:

    def test_notificar_meta_estourada(self) -> None:
        notificador = NotificarMetaEstourada(limite_alerta=500.0)
        ev_alto = LancamentoRegistradoEvent(
            1, "TV", 1500.0, date(2026, 8, 10), "Eletrônicos", "debito"
        )
        ev_baixo = LancamentoRegistradoEvent(
            2, "Lanche", 30.0, date(2026, 8, 10), "Alimentação", "debito"
        )

        notificador(ev_alto)
        notificador(ev_baixo)

        assert len(notificador.notificacoes_enviadas) == 1
        assert "TV" in notificador.notificacoes_enviadas[0]

    def test_registrar_auditoria(self) -> None:
        auditoria = RegistroAuditoriaEmMemoria()
        manipulador = ManipuladorRegistrarAuditoria(auditoria)
        ev = LancamentoRegistradoEvent(
            1, "Salário", 5000.0, date(2026, 8, 1), "Renda", "credito"
        )

        manipulador(ev)
        logs = auditoria.obter_registros()
        assert len(logs) == 1
        assert "AUDITORIA" in logs[0]