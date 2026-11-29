from datetime import date

from financeiro.composicao import montar_aplicacao


def executar_cenario_demonstracao() -> None:
    print("=== EXECUTANDO CENÁRIO DEMONSTRATIVO (MÓDULO 6) ===")
    app = montar_aplicacao(armazenamento="memoria", limite_meta=300.0)

    print("\n1. Registrando Lançamentos...")
    app.registrar_lancamento.executar(
        "Supermercado", 150.0, date(2026, 8, 10), "Alimentação", "debito"
    )
    app.registrar_lancamento.executar(
        "Salário", 4500.0, date(2026, 8, 5), "Renda", "credito"
    )
    # Lançamento acima da meta (300.0) -> Deve disparar evento e alerta
    app.registrar_lancamento.executar(
        "Notebook Novo", 1200.0, date(2026, 8, 15), "Eletrônicos", "debito"
    )

    print("\n2. Notificações de Meta Disparadas:")
    for notif in app.notificador_meta.notificacoes_enviadas:
        print(f" -> {notif}")

    print("\n3. Logs de Auditoria Gravados:")
    for log in app.auditoria.obter_registros():
        print(f" -> {log}")

    print("\n4. Gerando Relatório Mensal:")
    relatorio = app.gerar_relatorio_mensal.executar(
        date(2026, 8, 1), date(2026, 8, 31)
    )
    print(relatorio)
    print("\n=== FIM DO CENÁRIO ===")