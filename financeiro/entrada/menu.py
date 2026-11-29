from datetime import date

from financeiro.composicao import Aplicacao, montar_aplicacao


class MenuCLI:

    def __init__(self, app: Aplicacao | None = None) -> None:
        self.app = app or montar_aplicacao(
            armazenamento="sqlite", caminho_banco="financeiro_app.db"
        )

    def exibir_menu(self) -> None:
        print("\n" + "=" * 40)
        print(" SISTEMA DE CONTROLE FINANCEIRO (MÓDULO 6)")
        print("=" * 40)
        print("1. Registrar Lançamento")
        print("2. Listar Todos os Lançamentos")
        print("3. Gerar Relatório Mensal")
        print("4. Ver Registros de Auditoria")
        print("5. Ver Alertas de Meta")
        print("0. Sair")
        print("=" * 40)

    def executar(self) -> None:
        while True:
            self.exibir_menu()
            opcao = input("Escolha uma opção: ").strip()

            if opcao == "1":
                self._registrar_lancamento()
            elif opcao == "2":
                self._listar_lancamentos()
            elif opcao == "3":
                self._gerar_relatorio()
            elif opcao == "4":
                self._ver_auditoria()
            elif opcao == "5":
                self._ver_alertas()
            elif opcao == "0":
                print("Saindo do sistema. Até logo!")
                break
            else:
                print("Opção inválida! Tente novamente.")

    def _registrar_lancamento(self) -> None:
        try:
            desc = input("Descrição: ").strip()
            valor = float(input("Valor (R$): "))
            data_str = input("Data (AAAA-MM-DD): ").strip()
            categoria = input("Categoria: ").strip()
            tipo = input("Tipo (debito/credito): ").strip().lower()

            dt = date.fromisoformat(data_str)
            lancamento = self.app.registrar_lancamento.executar(
                desc, valor, dt, categoria, tipo
            )
            print(f" Lançamento registrado com sucesso! ID: {lancamento.id}")
        except Exception as e:
            print(f" Erro ao registrar lançamento: {e}")

    def _listar_lancamentos(self) -> None:
        lancamentos = self.app.consultar_lancamento.listar_todos()
        if not lancamentos:
            print("Nenhum lançamento encontrado.")
            return
        print("\n--- LISTA DE LANÇAMENTOS ---")
        for l in lancamentos:
            print(
                f"ID {l.id} | {l.data} | {l.tipo.upper():7} | R$ {l.valor:8.2f} | {l.categoria.nome} - {l.descricao}"
            )

    def _gerar_relatorio(self) -> None:
        try:
            inicio_str = input("Data Inicial (AAAA-MM-DD): ").strip()
            fim_str = input("Data Final (AAAA-MM-DD): ").strip()
            rel = self.app.gerar_relatorio_mensal.executar(
                date.fromisoformat(inicio_str), date.fromisoformat(fim_str)
            )
            print("\n" + rel)
        except Exception as e:
            print(f" Erro ao gerar relatório: {e}")

    def _ver_auditoria(self) -> None:
        registros = self.app.auditoria.obter_registros()
        print("\n--- REGISTROS DE AUDITORIA ---")
        if not registros:
            print("Nenhum registro de auditoria até o momento.")
        for r in registros:
            print(f" • {r}")

    def _ver_alertas(self) -> None:
        alertas = self.app.notificador_meta.notificacoes_enviadas
        print("\n--- ALERTAS DE META EXCEDIDA ---")
        if not alertas:
            print("Nenhum alerta de meta registrado.")
        for a in alertas:
            print(f" alerta {a}")