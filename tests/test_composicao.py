from datetime import date

import pytest

from financeiro.composicao import montar_aplicacao


class TestComposicao:

    @pytest.mark.parametrize("armazenamento", ["memoria", "sqlite"])
    def test_aplicacao_completa_com_eventos(self, armazenamento: str) -> None:
        app = montar_aplicacao(
            armazenamento=armazenamento, limite_meta=200.0
        )

        # Registra um lançamento alto (300.0 > 200.0)
        l = app.registrar_lancamento.executar(
            "Teclado", 300.0, date(2026, 8, 10), "Tecnologia", "debito"
        )
        assert l.id is not None

        # Verifica se o evento disparou a auditoria e o alerta de meta
        assert len(app.auditoria.obter_registros()) == 1
        assert len(app.notificador_meta.notificacoes_enviadas) == 1