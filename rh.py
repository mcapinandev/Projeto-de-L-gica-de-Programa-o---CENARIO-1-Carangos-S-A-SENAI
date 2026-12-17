
"""
Carangos S/A
Integrantes: Matheus, Luka, Bruno, Henrique
Lógica de programação

Módulo responsável pelo cadastro de funcionários
e pelo cálculo da folha de pagamento.
"""

import re

from config import (
    MINIMO_FUNCIONARIOS,
    HORAS_PADRAO_MES,
    HORAS_MAXIMAS_MES,
    DEDUCAO_DEPENDENTE_IR,
    ACRESCIMO_HORA_EXTRA,
    VALORES_HORA_CARGOS,
    CARGOS_COM_HORA_EXTRA,
    FAIXAS_INSS,
    TETO_DESCONTO_INSS,
    FAIXAS_IRRF
)

from utils import ler_inteiro, ler_texto, ler_opcao

from relatorio_modelo import criar_cabecalho, salvar_relatorio


def formatar_moeda(valor):
    """Formata um valor no padrão monetário brasileiro."""
    valor = f"{valor:,.2f}"
    valor = valor.replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {valor}"


def normalizar_cpf(cpf):
    """Remove pontuação do CPF e verifica se possui 11 dígitos."""
    cpf = re.sub(r"\D", "", cpf)

    if len(cpf) != 11:
        raise ValueError("O CPF deve possuir 11 dígitos.")

    return cpf


def cadastrar_funcionario(dados_sistema):
    """Cadastra um funcionário no sistema."""

    funcionarios = dados_sistema.setdefault("funcionarios", [])

    print("\n========== CADASTRO DE FUNCIONÁRIO ==========")

    nome = ler_texto("Nome completo: ")

    while True:
        try:
            cpf_digitado = ler_texto("CPF: ")
            cpf = normalizar_cpf(cpf_digitado)

            if any(f["cpf"] == cpf for f in funcionarios):
                raise ValueError("Esse CPF já está cadastrado.")

            break

        except ValueError as erro:
            print(f"CPF inválido: {erro}")

    rg = ler_texto("RG: ")
    endereco = ler_texto("Endereço: ")
    telefone = ler_texto("Telefone: ")

    dependentes = ler_inteiro(
        "Quantidade de dependentes: ",
        minimo=0
    )

    cargos = list(VALORES_HORA_CARGOS.keys())

    print("\nCargos disponíveis:")

    for i, cargo in enumerate(cargos, start=1):
        print(f"{i} - {cargo}")

    opcao_cargo = ler_opcao(
        "Escolha o cargo: ",
        [str(i) for i in range(1, len(cargos) + 1)]
    )

    cargo = cargos[int(opcao_cargo) - 1]

    limite_horas = HORAS_MAXIMAS_MES

    if cargo not in CARGOS_COM_HORA_EXTRA:
        limite_horas = HORAS_PADRAO_MES

    horas = ler_inteiro(
        f"Horas trabalhadas no mês (máximo {limite_horas}): ",
        minimo=0,
        maximo=limite_horas
    )

    funcionario = {
        "nome": nome,
        "cpf": cpf,
        "rg": rg,
        "endereco": endereco,
        "telefone": telefone,
        "dependentes": dependentes,
        "cargo": cargo,
        "horas": horas
    }

    funcionarios.append(funcionario)

    print("\nFuncionário cadastrado com sucesso!")
    print(f"Total de funcionários: {len(funcionarios)}")


def listar_funcionarios(dados_sistema):
    """Exibe todos os funcionários cadastrados."""

    funcionarios = dados_sistema.get("funcionarios", [])

    print("\n========== FUNCIONÁRIOS CADASTRADOS ==========")

    if not funcionarios:
        print("Nenhum funcionário cadastrado.")
        return

    for i, funcionario in enumerate(funcionarios, start=1):
        print(f"\nFuncionário {i}")
        print(f"Nome: {funcionario['nome']}")
        print(f"CPF: {funcionario['cpf']}")
        print(f"Cargo: {funcionario['cargo']}")
        print(f"Horas trabalhadas: {funcionario['horas']}")


def pesquisar_funcionario(dados_sistema):
    """Pesquisa funcionários pelo nome completo ou parcial."""

    funcionarios = dados_sistema.get("funcionarios", [])

    if not funcionarios:
        print("\nNenhum funcionário cadastrado.")
        return

    pesquisa = ler_texto("\nDigite o nome que deseja pesquisar: ").lower()

    encontrados = [
        funcionario
        for funcionario in funcionarios
        if pesquisa in funcionario["nome"].lower()
    ]

    if not encontrados:
        print("Nenhum funcionário encontrado.")
        return

    for funcionario in encontrados:
        print("\n---------- FUNCIONÁRIO ----------")
        print(f"Nome: {funcionario['nome']}")
        print(f"CPF: {funcionario['cpf']}")
        print(f"Cargo: {funcionario['cargo']}")
        print(f"Telefone: {funcionario['telefone']}")


def calcular_inss(salario_bruto):
    """Calcula o desconto de INSS conforme a faixa salarial."""

    desconto = 0

    for limite, percentual in FAIXAS_INSS:
        if salario_bruto <= limite:
            desconto = salario_bruto * percentual
            break

    desconto = min(desconto, TETO_DESCONTO_INSS)

    return desconto


def calcular_irrf(base_calculo):
    """Calcula o desconto de IRRF conforme a faixa de tributação."""

    if base_calculo <= 0:
        return 0

    for limite, percentual, deducao in FAIXAS_IRRF:
        if base_calculo <= limite:
            imposto = (base_calculo * percentual) - deducao
            return max(0, imposto)

    return 0


def calcular_salario(funcionario):
    """Calcula salário bruto, descontos e salário líquido."""

    cargo = funcionario["cargo"]
    horas = funcionario["horas"]

    valor_hora = VALORES_HORA_CARGOS[cargo]

    horas_normais = min(horas, HORAS_PADRAO_MES)

    salario_base = horas_normais * valor_hora

    valor_horas_extras = 0

    if cargo in CARGOS_COM_HORA_EXTRA and horas > HORAS_PADRAO_MES:
        quantidade_extra = horas - HORAS_PADRAO_MES

        valor_horas_extras = (
            quantidade_extra
            * valor_hora
            * (1 + ACRESCIMO_HORA_EXTRA)
        )

    salario_bruto = salario_base + valor_horas_extras

    desconto_inss = calcular_inss(salario_bruto)

    base_irrf = (
        salario_bruto
        - desconto_inss
        - (funcionario["dependentes"] * DEDUCAO_DEPENDENTE_IR)
    )

    desconto_irrf = calcular_irrf(base_irrf)

    salario_liquido = (
        salario_bruto
        - desconto_inss
        - desconto_irrf
    )

    return {
        "salario_base": salario_base,
        "horas_extras": valor_horas_extras,
        "salario_bruto": salario_bruto,
        "inss": desconto_inss,
        "irrf": desconto_irrf,
        "salario_liquido": salario_liquido
    }


def exibir_folha_pagamento(dados_sistema):
    """Exibe os cálculos da folha de pagamento."""

    funcionarios = dados_sistema.get("funcionarios", [])

    print("\n========== FOLHA DE PAGAMENTO ==========")

    if not funcionarios:
        print("Nenhum funcionário cadastrado.")
        return

    total_folha = 0

    for funcionario in sorted(funcionarios, key=lambda f: f["nome"].lower()):

        salario = calcular_salario(funcionario)

        total_folha += salario["salario_bruto"]

        print(f"\nFuncionário: {funcionario['nome']}")
        print(f"Cargo: {funcionario['cargo']}")
        print(f"Salário base: {formatar_moeda(salario['salario_base'])}")
        print(f"Horas extras: {formatar_moeda(salario['horas_extras'])}")
        print(f"Salário bruto: {formatar_moeda(salario['salario_bruto'])}")
        print(f"INSS: {formatar_moeda(salario['inss'])}")
        print(f"IRRF: {formatar_moeda(salario['irrf'])}")
        print(f"Salário líquido: {formatar_moeda(salario['salario_liquido'])}")

        if salario["inss"] > 0 or salario["irrf"] > 0:
            print("Possui descontos de impostos.")
        else:
            print("Não possui descontos de impostos.")

    print("\n----------------------------------------")
    print(f"Total da folha (salários brutos): {formatar_moeda(total_folha)}")


def gerar_relatorio_rh(dados_sistema, formato):
    """Gera relatório de funcionários e folha de pagamento."""

    funcionarios = dados_sistema.get("funcionarios", [])

    if len(funcionarios) < MINIMO_FUNCIONARIOS:
        print(
            f"\nÉ necessário cadastrar pelo menos "
            f"{MINIMO_FUNCIONARIOS} funcionários para gerar o relatório."
        )
        return

    funcionarios_ordenados = sorted(
        funcionarios,
        key=lambda f: f["nome"].lower()
    )

    linhas = []
    dados_relatorio = []
    total_folha = 0

    for funcionario in funcionarios_ordenados:

        salario = calcular_salario(funcionario)

        total_folha += salario["salario_bruto"]

        linhas.append(
            f"Funcionário: {funcionario['nome']} | "
            f"Cargo: {funcionario['cargo']} | "
            f"Salário bruto: {formatar_moeda(salario['salario_bruto'])} | "
            f"Horas extras: {formatar_moeda(salario['horas_extras'])} | "
            f"INSS: {formatar_moeda(salario['inss'])} | "
            f"IRRF: {formatar_moeda(salario['irrf'])} | "
            f"Salário líquido: {formatar_moeda(salario['salario_liquido'])}"
        )

        dados_relatorio.append({
            "nome": funcionario["nome"],
            "cpf": funcionario["cpf"],
            "cargo": funcionario["cargo"],
            "horas": funcionario["horas"],
            **salario
        })

    cabecalho = criar_cabecalho(
        "Recursos Humanos",
        "Relatório de Funcionários e Folha de Pagamento",
        ["Matheus", "Luka", "Bruno", "Henrique"]
    )

    secoes = [
        {
            "titulo": "Funcionários e folha de pagamento",
            "linhas": linhas
        }
    ]

    resumo = {
        "total_funcionarios": len(funcionarios),
        "total_folha_bruta": total_folha
    }

    salvar_relatorio(
        cabecalho,
        secoes,
        dados_relatorio,
        resumo,
        formato
    )

    print("\nRelatório de RH gerado com sucesso!")


def menu(dados_sistema):
    """Apresenta o menu principal do módulo de Recursos Humanos."""

    while True:
        funcionarios = dados_sistema.get("funcionarios", [])

        print("\n========== RECURSOS HUMANOS ==========")
        print(f"Funcionários cadastrados: {len(funcionarios)}")
        print(f"Cadastro mínimo para relatório: {MINIMO_FUNCIONARIOS}")
        print("1 - Cadastrar funcionário")
        print("2 - Listar funcionários")
        print("3 - Pesquisar funcionário")
        print("4 - Exibir folha de pagamento")
        print("5 - Gerar relatório")
        print("0 - Voltar ao menu principal")

        opcao = ler_opcao(
            "\nEscolha uma opção: ",
            ["0", "1", "2", "3", "4", "5"]
        )

        try:
            if opcao == "1":
                cadastrar_funcionario(dados_sistema)

            elif opcao == "2":
                listar_funcionarios(dados_sistema)

            elif opcao == "3":
                pesquisar_funcionario(dados_sistema)

            elif opcao == "4":
                exibir_folha_pagamento(dados_sistema)

            elif opcao == "5":
                formato = ler_opcao(
                    "Formato do relatório (1-TXT / 2-JSON): ",
                    ["1", "2"]
                )

                formato = "txt" if formato == "1" else "json"

                gerar_relatorio_rh(dados_sistema, formato)

            elif opcao == "0":
                print("Voltando ao menu principal...")
                break

        except (ValueError, KeyError) as erro:
            print(f"Não foi possível executar a operação: {erro}")


if __name__ == "__main__":
    dados_teste = {}
    menu(dados_teste)
