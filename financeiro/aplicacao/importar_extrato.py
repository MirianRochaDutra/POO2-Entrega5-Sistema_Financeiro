from financeiro.aplicacao.barramento_eventos import BarramentoEventos
from financeiro.dominio.criador_importador import CriadorImportador
from financeiro.dominio.criador_leitor import CriadorLeitor
from financeiro.dominio.eventos import LancamentoRegistradoEvent
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.repositorio_lancamento import RepositorioLancamento


class ImportarExtrato:

    def __init__(
        self,
        repositorio: RepositorioLancamento,
        criador_leitor: CriadorLeitor,
        criador_importador: CriadorImportador,
        barramento: BarramentoEventos | None = None,
    ) -> None:
        self._repositorio = repositorio
        self._criador_leitor = criador_leitor
        self._criador_importador = criador_importador
        self._barramento = barramento

    def executar(
        self,
        caminho: str,
        extensao: str,
        banco: str,
    ) -> list[Lancamento]:
        leitor = self._criador_leitor.criar(extensao)
        lancamentos_lidos = leitor.ler(caminho)

        importador = self._criador_importador.criar(banco)
        lancamentos_importados = importador.importar(lancamentos_lidos)

        for lancamento in lancamentos_importados:
            self._repositorio.adicionar(lancamento)
            if self._barramento and lancamento.id is not None:
                evento = LancamentoRegistradoEvent(
                    id_lancamento=lancamento.id,
                    descricao=lancamento.descricao,
                    valor=lancamento.valor,
                    data=lancamento.data,
                    categoria=lancamento.categoria.nome,
                    tipo=lancamento.tipo,
                )
                self._barramento.publicar(evento)

        return lancamentos_importados
    