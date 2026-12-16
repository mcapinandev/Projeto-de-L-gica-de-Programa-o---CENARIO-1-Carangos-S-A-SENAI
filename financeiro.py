
"""
Carangos S/A
Integrantes: Matheus, Luka, Bruno, Henrique
Lógica de programação

Módulo responsável pelo controle financeiro da empresa.
"""

from math import ceil

from config import (
    MARGEM_LUCRO,
    CAPACIDADE_MENSAL_TOTAL,
    MESES_ANO
)

from utils import ler_float, ler_opcao

from relatorio_modelo import criar_cabecalho, salvar_relatorio


def formatar_moeda(valor):
    """Formata valores monetários no padrão brasileiro."""

    valor = f"{valor:,.2f}"
    valor = valor.replace(",", "X")
    valor = valor.replace(".", ",")
    valor = valor.replace("X", ".")

    return f"R$ {valor}"


def cadastrar_despesas(dados_sistema):
    """Registra as despesas fixas mensais da empresa."""

    print("\n========== DESPESAS FIXAS ==========")

    despesas = {}

    despesas["agua"] = ler_float(
        "Despesa mensal com água: R$ ",
        minimo=0
    )

    despesas["energia"] = ler_float(
        "Despesa mensal com energia elétrica: R$ ",
        minimo=0
    )

    despesas["salarios"] = ler_float(
        "Despesa mensal com salários: R$ ",
        minimo=0
    )

    despesas["impostos"] = ler_float(
        "Despesa mensal com impostos: R$ ",
        minimo=0
    )

    despesas["total"] = sum([
        despesas["agua"],
        despesas["energia"],
        despesas["salarios"],
        despesas["impostos"]
    ])

    dados_sistema["despesas_fixas"] = despesas

    print("\nDespesas cadastradas com sucesso!")
    print(f"Total mensal: {formatar_moeda(despesas['total'])}")


def obter_dados_financeiros(dados_sistema):
    """Obtém os dados necessários para os cálculos financeiros."""

    despesas = dados_sistema.get("despesas_fixas")

    if not despesas:
        print("\nDespesas fixas ainda não cadastradas.")
        cadastrar_despesas(dados_sistema)
        despesas = dados_sistema["despesas_fixas"]

    custo_insumos = dados_sistema.get("custo_insumos_veiculo")

    if custo_insumos is None:
        print("\nDados do módulo de estoque ainda não disponíveis.")

        custo_insumos = ler_float(
            "Informe o custo dos insumos por veículo: R$ ",
            minimo=0
        )

        dados_sistema["custo_insumos_veiculo"] = custo_insumos

    producao_mensal = dados_sistema.get("producao_mensal_real")

    if producao_mensal is None:
        print("\nDados do módulo operacional ainda não disponíveis.")

        producao_mensal = ler_float(
            "Informe a produção mensal real de veículos: ",
            minimo=1
        )

        dados_sistema["producao_mensal_real"] = producao_mensal

    return despesas, custo_insumos, producao_mensal


def calcular_indicadores(despesas, custo_insumos, producao_mensal):
    """Calcula os custos, preço de venda, lucro e ponto de equilíbrio."""

    total_despesas = despesas["total"]

    # Custo ideal considerando a capacidade máxima da fábrica.
    custo_fixo_ideal = total_despesas / CAPACIDADE_MENSAL_TOTAL

    custo_unitario_ideal = custo_fixo_ideal + custo_insumos

    preco_venda = custo_unitario_ideal * (1 + MARGEM_LUCRO)

    # Custo real considerando a produção mensal informada.
    custo_fixo_real = total_despesas / producao_mensal

    custo_unitario_real = custo_fixo_real + custo_insumos

    faturamento_mensal = preco_venda * producao_mensal

    custo_total_mensal = custo_unitario_real * producao_mensal

    lucro_mensal = faturamento_mensal - custo_total_mensal

    faturamento_anual = faturamento_mensal * MESES_ANO

    custo_total_anual = custo_total_mensal * MESES_ANO

    lucro_anual = lucro_mensal * MESES_ANO

    # Calcula a quantidade necessária para cobrir as despesas fixas.
    margem_contribuicao = preco_venda - custo_insumos

    if margem_contribuicao > 0:
        ponto_equilibrio = ceil(
            total_despesas / margem_contribuicao
        )
    else:
        ponto_equilibrio = None

    return {
        "despesas_fixas": total_despesas,
        "custo_insumos_veiculo": custo_insumos,
        "producao_mensal": producao_mensal,
        "custo_unitario_ideal": custo_unitario_ideal,
        "custo_unitario_real": custo_unitario_real,
        "preco_venda": preco_venda,
        "faturamento_mensal": faturamento_mensal,
        "custo_total_mensal": custo_total_mensal,
        "lucro_mensal": lucro_mensal,
        "faturamento_anual": faturamento_anual,
        "custo_total_anual": custo_total_anual,
        "lucro_anual": lucro_anual,
        "ponto_equilibrio": ponto_equilibrio
    }


def exibir_indicadores(dados_sistema):
    """Exibe os resultados financeiros da empresa."""

    print("\n========== INDICADORES FINANCEIROS ==========")

    despesas, custo_insumos, producao = obter_dados_financeiros(
        dados_sistema
    )

    resultados = calcular_indicadores(
        despesas,
        custo_insumos,
        producao
    )

    print("\n--- CUSTOS ---")

    print(
        f"Despesas fixas mensais: "
        f"{formatar_moeda(resultados['despesas_fixas'])}"
    )

    print(
        f"Custo dos insumos por veículo: "
        f"{formatar_moeda(resultados['custo_insumos_veiculo'])}"
    )

    print(
        f"Custo unitário ideal: "
        f"{formatar_moeda(resultados['custo_unitario_ideal'])}"
    )

    print(
        f"Custo unitário real: "
        f"{formatar_moeda(resultados['custo_unitario_real'])}"
    )

    print(
        f"Preço de venda sugerido: "
        f"{formatar_moeda(resultados['preco_venda'])}"
    )

    print("\n--- RESULTADOS MENSAIS ---")

    print(
        f"Faturamento: "
        f"{formatar_moeda(resultados['faturamento_mensal'])}"
    )

    print(
        f"Custo total: "
        f"{formatar_moeda(resultados['custo_total_mensal'])}"
    )

    print(
        f"Lucro/prejuízo: "
        f"{formatar_moeda(resultados['lucro_mensal'])}"
    )

    if resultados["lucro_mensal"] < 0:
        print("ATENÇÃO: A empresa está operando com PREJUÍZO.")
    else:
        print("A empresa está operando com LUCRO.")

    print("\n--- RESULTADOS ANUAIS ---")

    print(
        f"Faturamento anual: "
        f"{formatar_moeda(resultados['faturamento_anual'])}"
    )

    print(
        f"Custo total anual: "
        f"{formatar_moeda(resultados['custo_total_anual'])}"
    )

    print(
        f"Lucro/prejuízo anual: "
        f"{formatar_moeda(resultados['lucro_anual'])}"
    )

    print("\n--- PONTO DE EQUILÍBRIO ---")

    if resultados["ponto_equilibrio"] is None:
        print("Não foi possível calcular o ponto de equilíbrio.")
    else:
        print(
            f"Quantidade necessária: "
            f"{resultados['ponto_equilibrio']} veículos"
        )


def gerar_relatorio_financeiro(dados_sistema, formato):
    """Gera o relatório financeiro em TXT ou JSON."""

    despesas, custo_insumos, producao = obter_dados_financeiros(
        dados_sistema
    )

    resultados = calcular_indicadores(
        despesas,
        custo_insumos,
        producao
    )

    linhas = [
        f"Despesas fixas mensais: {formatar_moeda(resultados['despesas_fixas'])}",
        f"Custo dos insumos por veículo: {formatar_moeda(resultados['custo_insumos_veiculo'])}",
        f"Produção mensal: {resultados['producao_mensal']:.2f}",
        f"Custo unitário ideal: {formatar_moeda(resultados['custo_unitario_ideal'])}",
        f"Custo unitário real: {formatar_moeda(resultados['custo_unitario_real'])}",
        f"Preço de venda: {formatar_moeda(resultados['preco_venda'])}",
        f"Faturamento mensal: {formatar_moeda(resultados['faturamento_mensal'])}",
        f"Custo total mensal: {formatar_moeda(resultados['custo_total_mensal'])}",
        f"Lucro/prejuízo mensal: {formatar_moeda(resultados['lucro_mensal'])}",
        f"Faturamento anual: {formatar_moeda(resultados['faturamento_anual'])}",
        f"Custo total anual: {formatar_moeda(resultados['custo_total_anual'])}",
        f"Lucro/prejuízo anual: {formatar_moeda(resultados['lucro_anual'])}"
    ]

    if resultados["ponto_equilibrio"] is None:
        linhas.append("Ponto de equilíbrio: não calculado.")
    else:
        linhas.append(
            f"Ponto de equilíbrio: "
            f"{resultados['ponto_equilibrio']} veículos"
        )

    secoes = [{
        "titulo": "Indicadores financeiros",
        "linhas": linhas
    }]

    resumo = resultados.copy()

    cabecalho = criar_cabecalho(
        "Financeiro",
        "Relatório Financeiro",
        ["Matheus", "Luka", "Bruno", "Henrique"]
    )

    salvar_relatorio(
        cabecalho,
        secoes,
        resultados,
        resumo,
        formato
    )

    print("\nRelatório financeiro gerado com sucesso!")


def menu(dados_sistema):
    """Apresenta as opções do módulo financeiro."""

    while True:

        print("\n========== MÓDULO FINANCEIRO ==========")
        print("1 - Cadastrar despesas fixas")
        print("2 - Exibir indicadores financeiros")
        print("3 - Gerar relatório")
        print("0 - Voltar ao menu principal")

        opcao = ler_opcao(
            "Escolha uma opção: ",
            ["0", "1", "2", "3"]
        )

        if opcao == "1":
            cadastrar_despesas(dados_sistema)

        elif opcao == "2":
            exibir_indicadores(dados_sistema)

        elif opcao == "3":

            formato_opcao = ler_opcao(
                "Formato (1-TXT / 2-JSON): ",
                ["1", "2"]
            )

            formato = "txt" if formato_opcao == "1" else "json"

            try:
                gerar_relatorio_financeiro(dados_sistema, formato)

            except ValueError as erro:
                print(f"Erro ao gerar relatório: {erro}")

        elif opcao == "0":
            print("Voltando ao menu principal...")
            break


if __name__ == "__main__":
    dados_teste = {}
    menu(dados_teste)
