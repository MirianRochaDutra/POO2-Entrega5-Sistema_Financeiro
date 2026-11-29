import sys

from financeiro.entrada.cenario import executar_cenario_demonstracao
from financeiro.entrada.menu import MenuCLI

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        executar_cenario_demonstracao()
    else:
        menu = MenuCLI()
        menu.executar()
