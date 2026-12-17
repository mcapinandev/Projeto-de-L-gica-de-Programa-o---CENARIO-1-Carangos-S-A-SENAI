
"""
Carangos S/A
Integrantes: Matheus, Luka, Bruno, Henrique
Lógica de programação

Módulo responsável pelo controle e análise da produção.
"""

from config import (
    DIAS_SEMANA,
    DIAS_MES,
    MESES_ANO,
    CAPACIDADE_POR_TURNO,
    CAPACIDADE_MENSAL_POR_TURNO,
    CAPACIDADE_MENSAL_TOTAL,
    CAPACIDADE_DOIS_TURNOS,
    CAPACIDADE_DIARIA,
    NOMES_TURNOS,
    TURNOS
)

from utils import ler_inteiro, ler_opcao

from relatorio_modelo import criar_cabecalho, salvar_relatorio


def formatar_percentual(valor):
    """Formata um percentual com duas casas decimais."""
    return f"{valor:.2f}%"


def registrar_producao(dados_sistema):
    """Registra a produção dos três turnos durante seis dias."""

    print("\n========== REGISTRO DE PRODUÇÃO ==========")

    producao = dados_sistema.get("producao")

    if producao:
        confirmar = ler_opcao(
            "Já existe uma produção registrada. Deseja substituir? (S/N): ",
            ["S", "N", "s", "n"]
        )

        if confirmar.lower() == "n":
            print("Registro mantido.")
            return

    producao = {
        "manha": [],
        "tarde": [],
        "noite": []
    }

    dias = [
        "Segunda-feira",
        "Terça-feira",
        "Quarta-feira",
        "Quinta-feira",
        "Sexta-feira",
        "Sábado"
    ]

    for turno in TURNOS:

        print(f"\n========== TURNO {NOMES_TURNOS[turno].upper()} ==========")

        for dia in dias:

            quantidade = ler_inteiro(
                f"Produção de {dia}: ",
                minimo=0
            )

            capacidade = CAPACIDADE_POR_TURNO[turno]

            if quantidade > capacidade:
                print(
                    f"Atenção! A capacidade diária desse turno "
                    f"é de {capacidade:.0f} veículos."
                )

                confirmar = ler_opcao(
                    "Deseja confirmar essa produção? (S/N): ",
                    ["S", "N", "s", "n"]
                )

                if confirmar.lower() == "n":
                    quantidade = ler_inteiro(
                        f"Informe novamente a produção de {dia}: ",
                        minimo=0,
                        maximo=int(capacidade)
                    )

            producao[turno].append(quantidade)

    dados_sistema["producao"] = producao

    atualizar_dados_sistema(dados_sistema)

    print("\nProdução semanal registrada com sucesso!")


def calcular_indicadores(producao):
    """Calcula totais, médias, projeções e eficiência da produção."""

    resultados = {}

    total_geral = 0

    for turno in TURNOS:

        total_turno = sum(producao[turno])

        media_diaria = total_turno / DIAS_SEMANA

        producao_mensal = media_diaria * DIAS_MES

        producao_anual = producao_mensal * MESES_ANO

        capacidade_mensal = CAPACIDADE_MENSAL_POR_TURNO[turno]

        eficiencia = (producao_mensal / capacidade_mensal) * 100

        diferenca = capacidade_mensal - producao_mensal

        if eficiencia >= 95:
            classificacao = "Excelente"
        elif eficiencia >= 85:
            classificacao = "Adequada"
        else:
            classificacao = "Abaixo da meta"

        resultados[turno] = {
            "total_semanal": total_turno,
            "media_diaria": media_diaria,
            "producao_mensal": producao_mensal,
            "producao_anual": producao_anual,
            "capacidade_mensal": capacidade_mensal,
            "eficiencia": eficiencia,
            "diferenca": diferenca,
            "classificacao": classificacao
        }

        total_geral += total_turno

    media_geral_diaria = total_geral / DIAS_SEMANA

    producao_mensal_real = media_geral_diaria * DIAS_MES

    producao_anual_real = producao_mensal_real * MESES_ANO

    eficiencia_geral = (
        producao_mensal_real / CAPACIDADE_MENSAL_TOTAL
    ) * 100

    diferenca_geral = CAPACIDADE_MENSAL_TOTAL - producao_mensal_real

    if eficiencia_geral >= 95:
        classificacao_geral = "Excelente"
    elif eficiencia_geral >= 85:
        classificacao_geral = "Adequada"
    else:
        classificacao_geral = "Abaixo da meta"

    resultados["geral"] = {
        "total_semanal": total_geral,
        "media_diaria": media_geral_diaria,
        "producao_mensal": producao_mensal_real,
        "producao_anual": producao_anual_real,
        "capacidade_mensal": CAPACIDADE_MENSAL_TOTAL,
        "eficiencia": eficiencia_geral,
        "diferenca": diferenca_geral,
        "classificacao": classificacao_geral
    }

    return resultados


def atualizar_dados_sistema(dados_sistema):
    """Compartilha os resultados com os outros módulos."""

    producao = dados_sistema.get("producao")

    if not producao:
        return

    resultados = calcular_indicadores(producao)

    dados_sistema["producao_diaria_media"] = (
        resultados["geral"]["media_diaria"]
    )

    dados_sistema["producao_mensal_real"] = (
        resultados["geral"]["producao_mensal"]
    )


def exibir_producao(producao):
    """Exibe os registros de produção da semana."""

    print("\n========== PRODUÇÃO REGISTRADA ==========")

    dias = [
        "Segunda-feira",
        "Terça-feira",
        "Quarta-feira",
        "Quinta-feira",
        "Sexta-feira",
        "Sábado"
    ]

    if not producao:
        print("Nenhuma produção registrada.")
        return

    for indice, dia in enumerate(dias):

        print(f"\n{dia}")

        for turno in TURNOS:
            print(
                f"{NOMES_TURNOS[turno]}: "
                f"{producao[turno][indice]} veículos"
            )


def exibir_indicadores(producao):
    """Exibe os indicadores de desempenho da produção."""

    print("\n========== INDICADORES DE PRODUÇÃO ==========")

    if not producao:
        print("Registre a produção antes de consultar os indicadores.")
        return

    resultados = calcular_indicadores(producao)

    for turno in TURNOS:

        item = resultados[turno]

        print(f"\n--- TURNO {NOMES_TURNOS[turno].upper()} ---")

        print(f"Total semanal: {item['total_semanal']} veículos")
        print(f"Média diária: {item['media_diaria']:.2f} veículos")
        print(f"Projeção mensal: {item['producao_mensal']:.2f} veículos")
        print(f"Projeção anual: {item['producao_anual']:.2f} veículos")
        print(f"Capacidade mensal: {item['capacidade_mensal']:.0f} veículos")
        print(f"Eficiência: {formatar_percentual(item['eficiencia'])}")
        print(f"Diferença para a capacidade: {item['diferenca']:.2f} veículos")
        print(f"Classificação: {item['classificacao']}")

    geral = resultados["geral"]

    print("\n--- PRODUÇÃO GERAL ---")

    print(f"Total semanal: {geral['total_semanal']} veículos")
    print(f"Média diária: {geral['media_diaria']:.2f} veículos")
    print(f"Projeção mensal: {geral['producao_mensal']:.2f} veículos")
    print(f"Projeção anual: {geral['producao_anual']:.2f} veículos")
    print(f"Capacidade mensal: {geral['capacidade_mensal']:.0f} veículos")
    print(f"Eficiência: {formatar_percentual(geral['eficiencia'])}")
    print(f"Diferença para a capacidade: {geral['diferenca']:.2f} veículos")
    print(f"Classificação: {geral['classificacao']}")


def simular_turnos():
    """Compara a capacidade de produção com dois e três turnos."""

    print("\n========== SIMULAÇÃO DE TURNOS ==========")

    capacidade_dois = CAPACIDADE_DOIS_TURNOS
    capacidade_tres = CAPACIDADE_MENSAL_TOTAL

    aumento = capacidade_tres - capacidade_dois

    percentual = (aumento / capacidade_dois) * 100

    print(f"Capacidade com dois turnos: {capacidade_dois:.0f} veículos/mês")
    print(f"Capacidade com três turnos: {capacidade_tres:.0f} veículos/mês")
    print(f"Aumento: {aumento:.0f} veículos/mês")
    print(f"Aumento percentual: {formatar_percentual(percentual)}")


def gerar_relatorio_operacional(dados_sistema, formato):
    """Gera o relatório operacional em TXT ou JSON."""

    producao = dados_sistema.get("producao")

    if not producao:
        print("Registre a produção antes de gerar o relatório.")
        return

    resultados = calcular_indicadores(producao)

    linhas = []

    for turno in TURNOS:

        item = resultados[turno]

        linhas.append(f"Turno: {NOMES_TURNOS[turno]}")
        linhas.append(f"Total semanal: {item['total_semanal']}")
        linhas.append(f"Média diária: {item['media_diaria']:.2f}")
        linhas.append(f"Produção mensal: {item['producao_mensal']:.2f}")
        linhas.append(f"Produção anual: {item['producao_anual']:.2f}")
        linhas.append(f"Eficiência: {formatar_percentual(item['eficiencia'])}")
        linhas.append(f"Classificação: {item['classificacao']}")
        linhas.append("-----------------------------------")

    geral = resultados["geral"]

    linhas.append("PRODUÇÃO GERAL")
    linhas.append(f"Total semanal: {geral['total_semanal']}")
    linhas.append(f"Média diária: {geral['media_diaria']:.2f}")
    linhas.append(f"Produção mensal: {geral['producao_mensal']:.2f}")
    linhas.append(f"Produção anual: {geral['producao_anual']:.2f}")
    linhas.append(f"Eficiência: {formatar_percentual(geral['eficiencia'])}")
    linhas.append(f"Classificação: {geral['classificacao']}")

    secoes = [{
        "titulo": "Indicadores de produção",
        "linhas": linhas
    }]

    resumo = {
        "producao_diaria_media": geral["media_diaria"],
        "producao_mensal_real": geral["producao_mensal"],
        "producao_anual_real": geral["producao_anual"],
        "eficiencia_geral": geral["eficiencia"],
        "classificacao_geral": geral["classificacao"]
    }

    cabecalho = criar_cabecalho(
        "Operacional",
        "Relatório de Produção",
        ["Matheus", "Luka", "Bruno", "Henrique"]
    )

    salvar_relatorio(
        cabecalho,
        secoes,
        producao,
        resumo,
        formato
    )

    print("\nRelatório operacional gerado com sucesso!")


def menu(dados_sistema):
    """Apresenta as opções do módulo operacional."""

    producao = dados_sistema.get("producao", {})

    while True:

        print("\n========== MÓDULO OPERACIONAL ==========")
        print("1 - Registrar produção semanal")
        print("2 - Visualizar produção registrada")
        print("3 - Exibir indicadores de produção")
        print("4 - Simular dois e três turnos")
        print("5 - Gerar relatório")
        print("0 - Voltar ao menu principal")

        opcao = ler_opcao(
            "Escolha uma opção: ",
            ["0", "1", "2", "3", "4", "5"]
        )

        if opcao == "1":
            registrar_producao(dados_sistema)
            producao = dados_sistema.get("producao", {})

        elif opcao == "2":
            exibir_producao(producao)

        elif opcao == "3":
            exibir_indicadores(producao)

        elif opcao == "4":
            simular_turnos()

        elif opcao == "5":

            formato_opcao = ler_opcao(
                "Formato (1-TXT / 2-JSON): ",
                ["1", "2"]
            )

            formato = "txt" if formato_opcao == "1" else "json"

            try:
                gerar_relatorio_operacional(dados_sistema, formato)

            except ValueError as erro:
                print(f"Erro ao gerar relatório: {erro}")

        elif opcao == "0":
            atualizar_dados_sistema(dados_sistema)
            print("Voltando ao menu principal...")
            break


if __name__ == "__main__":
    dados_teste = {}
    menu(dados_teste)
