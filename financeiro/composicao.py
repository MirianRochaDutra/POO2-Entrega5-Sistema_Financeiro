import sqlite3
from dataclasses import dataclass

from financeiro.aplicacao.barramento_eventos import BarramentoEventos
from financeiro.aplicacao.consultar_lancamento import ConsultarLancamento
from financeiro.aplicacao.gerar_relatorio_mensal import GerarRelatorioMensal
from financeiro.aplicacao.importar_extrato import ImportarExtrato
from financeiro.aplicacao.manipuladores.notificar_meta_estourada import (
    NotificarMetaEstourada,
)
from financeiro.aplicacao.manipuladores.registrar_auditoria import (
    ManipuladorRegistrarAuditoria,
)
from financeiro.aplicacao.registrar_lancamento import RegistrarLancamento
from financeiro.aplicacao.registro_auditoria import RegistroAuditoria
from financeiro.dominio.criador_importador import CriadorImportador
from financeiro.dominio.criador_leitor import CriadorLeitor
from financeiro.dominio.eventos import LancamentoRegistradoEvent
from financeiro.dominio.exportador_relatorio import ExportadorCSV
from financeiro.infraestrutura.barramento_em_memoria import (
    BarramentoEventosEmMemoria,
)
from financeiro.infraestrutura.esquema_sqlite import criar_esquema
from financeiro.infraestrutura.registro_auditoria_em_memoria import (
    RegistroAuditoriaEmMemoria,
)
from financeiro.infraestrutura.repositorio_lancamento_memoria import (
    RepositorioLancamentoMemoria,
)
from financeiro.infraestrutura.repositorio_lancamento_sqlite import (
    RepositorioLancamentoSQLite,
)


@dataclass
class Aplicacao:
    registrar_lancamento: RegistrarLancamento
    importar_extrato: ImportarExtrato
    gerar_relatorio_mensal: GerarRelatorioMensal
    consultar_lancamento: ConsultarLancamento
    barramento: BarramentoEventos
    auditoria: RegistroAuditoria
    notificador_meta: NotificarMetaEstourada


def montar_aplicacao(
    armazenamento: str = "sqlite",
    caminho_banco: str = ":memory:",
    limite_meta: float = 500.0,
) -> Aplicacao:
    if armazenamento == "memoria":
        repositorio = RepositorioLancamentoMemoria()
    elif armazenamento == "sqlite":
        conexao = sqlite3.connect(caminho_banco)
        criar_esquema(conexao)
        repositorio = RepositorioLancamentoSQLite(conexao)
    else:
        raise ValueError(f"Armazenamento desconhecido: {armazenamento}")

    barramento = BarramentoEventosEmMemoria()
    auditoria = RegistroAuditoriaEmMemoria()
    notificador_meta = NotificarMetaEstourada(limite_alerta=limite_meta)
    manipulador_auditoria = ManipuladorRegistrarAuditoria(auditoria)

    # Inscrição dos manipuladores nos eventos do barramento
    barramento.inscrever(LancamentoRegistradoEvent, notificador_meta)
    barramento.inscrever(LancamentoRegistradoEvent, manipulador_auditoria)

    criador_leitor = CriadorLeitor()
    criador_importador = CriadorImportador()
    exportador = ExportadorCSV()

    return Aplicacao(
        registrar_lancamento=RegistrarLancamento(repositorio, barramento),
        importar_extrato=ImportarExtrato(
            repositorio, criador_leitor, criador_importador, barramento
        ),
        gerar_relatorio_mensal=GerarRelatorioMensal(repositorio, exportador),
        consultar_lancamento=ConsultarLancamento(repositorio),
        barramento=barramento,
        auditoria=auditoria,
        notificador_meta=notificador_meta,
    )