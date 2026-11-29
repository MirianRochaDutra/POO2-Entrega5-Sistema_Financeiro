from datetime import date

from financeiro.dominio.leitor import LeitorCSV, LeitorJSON


class TestLeitor:

    def test_ler_csv(self, tmp_path) -> None:
        arquivo = tmp_path / "teste.csv"
        arquivo.write_text(
            "descricao,valor,data,categoria,tipo\n"
            "Mercado,100.0,2026-08-10,Alimentação,debito\n",
            encoding="utf-8",
        )
        leitor = LeitorCSV()
        resultado = leitor.ler(str(arquivo))
        assert len(resultado) == 1
        assert resultado[0].descricao == "Mercado"

    def test_ler_json(self, tmp_path) -> None:
        arquivo = tmp_path / "teste.json"
        arquivo.write_text(
            '[\n  {"descricao": "Freela", "valor": 500.0, "data": "2026-08-15", "categoria": "Renda", "tipo": "credito"}\n]',
            encoding="utf-8",
        )
        leitor = LeitorJSON()
        resultado = leitor.ler(str(arquivo))
        assert len(resultado) == 1
        assert resultado[0].valor == 500.0