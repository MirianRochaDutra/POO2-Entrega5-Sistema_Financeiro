from datetime import date

from financeiro.composicao import montar_aplicacao
from financeiro.entrada.menu import MenuCLI


class TestMenuCLI:

    def test_instanciacao_menu(self) -> None:
        app = montar_aplicacao("memoria")
        menu = MenuCLI(app)
        assert menu.app is not None