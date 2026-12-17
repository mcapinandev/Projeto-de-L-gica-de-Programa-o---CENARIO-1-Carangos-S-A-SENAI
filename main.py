
"""
Carangos S/A
Integrantes: Matheus, Luka, Bruno, Henrique
Lógica de programação

Ponto de entrada único do sistema.
"""

import operacional
import estoque
import financeiro
import rh

from utils import ler_opcao


def exibir_menu():
    """Mostra as opções principais do sistema."""

    print("\n" + "=" * 42)
    print("       SISTEMA CARANGOS S/A")
    print("=" * 42)
    print("1 - Módulo Operacional")
    print("2 - Módulo Estoque")
    print("3 - Módulo Financeiro")
    print("4 - Módulo Recursos Humanos")
    print("0 - Encerrar sistema")


def main():
    """Controla o menu principal e compartilha os dados entre os módulos."""

    dados_sistema = {}

    while True:
        exibir_menu()

        try:
            opcao = ler_opcao(
                "Escolha uma opção: ",
                ["0", "1", "2", "3", "4"]
            )

            if opcao == "1":
                operacional.menu(dados_sistema)

            elif opcao == "2":
                estoque.menu(dados_sistema)

            elif opcao == "3":
                financeiro.menu(dados_sistema)

            elif opcao == "4":
                rh.menu(dados_sistema)

            elif opcao == "0":
                print(
                    "\nSistema encerrado. Obrigado por utilizar "
                    "o Carangos S/A!"
                )
                break

        except KeyboardInterrupt:
            print("\nOperação interrompida pelo usuário.")
            break

        except (
            OSError,
            ValueError,
            KeyError,
            IndexError,
            ZeroDivisionError
        ) as erro:
            print(f"Ocorreu um problema: {erro}")
            print("Verifique os dados e tente novamente.")

        else:
            print("\nOperação do menu concluída.")

        finally:
            print("-" * 42)


if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        print("\nPrograma encerrado com segurança.")
