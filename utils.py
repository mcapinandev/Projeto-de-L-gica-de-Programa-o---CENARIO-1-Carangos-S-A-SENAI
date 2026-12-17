
"""
Carangos S/A
Integrantes: Matheus, Luka, Bruno, Henrique
Logica de programação

Funções auxiliares para leitura e validação de dados.
"""

from datetime import datetime, date


def ler_inteiro(mensagem, minimo=None, maximo=None):
    """Lê um número inteiro e verifica seus limites."""
    while True:
        try:
            valor = int(input(mensagem))

            if minimo is not None and valor < minimo:
                raise ValueError(
                    f"o valor deve ser maior ou igual a {minimo}"
                )

            if maximo is not None and valor > maximo:
                raise ValueError(
                    f"o valor deve ser menor ou igual a {maximo}"
                )

            return valor

        except ValueError as erro:
            print(f"Entrada inválida: {erro}. Tente novamente.")


def ler_float(mensagem, minimo=None, maximo=None):
    """Lê um número decimal e verifica seus limites."""
    while True:
        try:
            entrada = input(mensagem).replace(",", ".")
            valor = float(entrada)

            if minimo is not None and valor < minimo:
                raise ValueError(
                    f"o valor deve ser maior ou igual a {minimo}"
                )

            if maximo is not None and valor > maximo:
                raise ValueError(
                    f"o valor deve ser menor ou igual a {maximo}"
                )

            return valor

        except ValueError as erro:
            print(f"Entrada inválida: {erro}. Tente novamente.")


def ler_texto(mensagem):
    """Lê um texto e impede que o usuário deixe o campo vazio."""
    while True:
        texto = input(mensagem).strip()

        if texto:
            return texto

        print("O campo não pode ficar vazio. Tente novamente.")


def ler_data(mensagem):
    """Lê uma data no formato DD/MM/AAAA e impede datas futuras."""
    while True:
        try:
            entrada = input(mensagem)

            data_informada = datetime.strptime(
                entrada, "%d/%m/%Y"
            ).date()

            if data_informada > date.today():
                raise ValueError("a data não pode ser futura")

            return data_informada

        except ValueError as erro:
            print(f"Data inválida: {erro}. Use DD/MM/AAAA.")


def ler_opcao(mensagem, opcoes):
    """Lê uma opção e verifica se ela está entre as permitidas."""
    while True:
        try:
            opcao = input(mensagem).strip()

            if opcao not in opcoes:
                raise ValueError("escolha uma das opções disponíveis")

            return opcao

        except ValueError as erro:
            print(f"Opção inválida: {erro}. Tente novamente.")
