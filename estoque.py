
"""
Carangos S/A
Integrantes: Matheus, Luka, Bruno, Henrique
Lógica de programação

Módulo responsável pelo controle de estoque e insumos.
"""

from config import (
    MINIMO_INSUMOS,
    DIAS_SEMANA,
    DIAS_MES,
    MESES_ANO,
    DIAS_ALERTA_REPOSICAO,
    PRODUCAO_DIARIA_PADRAO
)

from utils import (
    ler_inteiro,
    ler_float,
    ler_texto,
    ler_data,
    ler_opcao
)

from relatorio_modelo import criar_cabecalho, salvar_relatorio


def normalizar_texto(texto):
    """Padroniza textos para facilitar comparações."""
    return " ".join(texto.strip().lower().split())


def formatar_moeda(valor):
    """Formata valores monetários no padrão brasileiro."""
    valor = f"{valor:,.2f}"
    valor = valor.replace(",", "X")
    valor = valor.replace(".", ",")
    valor = valor.replace("X", ".")
    return f"R$ {valor}"


def cadastrar_insumo(insumos):
    """Cadastra um novo insumo no estoque."""

    print("\n========== CADASTRO DE INSUMO ==========")

    codigo = ler_texto("Código do insumo: ")
    nome = ler_texto("Nome do insumo: ")

    for insumo in insumos:
        if (
            normalizar_texto(insumo["codigo"]) == normalizar_texto(codigo)
            or normalizar_texto(insumo["nome"]) == normalizar_texto(nome)
        ):
            print("Produto já cadastrado.")
            return

    data_fabricacao = ler_data(
        "Data de fabricação (DD/MM/AAAA): "
    )

    fornecedor = ler_texto("Fornecedor: ")

    quantidade = ler_inteiro(
        "Quantidade em estoque: ",
        minimo=0
    )

    valor_unitario = ler_float(
        "Preço de compra por unidade: R$ ",
        minimo=0.01
    )

    consumo_por_veiculo = ler_inteiro(
        "Consumo por veículo: ",
        minimo=1
    )

    novo_insumo = {
        "codigo": codigo,
        "nome": nome,
        "data_fabricacao": data_fabricacao,
        "fornecedor": fornecedor,
        "quantidade": quantidade,
        "valor_unitario": valor_unitario,
        "consumo_por_veiculo": consumo_por_veiculo
    }

    insumos.append(novo_insumo)

    print("\nInsumo cadastrado com sucesso!")


def listar_insumos(insumos):
    """Lista os insumos cadastrados."""

    print("\n========== LISTA DE INSUMOS ==========")

    if not insumos:
        print("Nenhum insumo cadastrado.")
        return

    for insumo in insumos:
        print(f"\nCódigo: {insumo['codigo']}")
        print(f"Nome: {insumo['nome']}")
        print(f"Fornecedor: {insumo['fornecedor']}")
        print(f"Quantidade: {insumo['quantidade']}")
        print(
            f"Preço unitário: "
            f"{formatar_moeda(insumo['valor_unitario'])}"
        )


def pesquisar_insumo(insumos):
    """Pesquisa insumos pelo código ou por parte do nome."""

    print("\n========== PESQUISAR INSUMO ==========")

    pesquisa = normalizar_texto(
        ler_texto("Digite o código ou nome do insumo: ")
    )

    encontrados = []

    for insumo in insumos:
        codigo = normalizar_texto(insumo["codigo"])
        nome = normalizar_texto(insumo["nome"])

        if codigo == pesquisa or pesquisa in nome:
            encontrados.append(insumo)

    if not encontrados:
        print("Insumo não encontrado.")
        return

    for insumo in encontrados:
        print(f"\nCódigo: {insumo['codigo']}")
        print(f"Nome: {insumo['nome']}")
        print(f"Fornecedor: {insumo['fornecedor']}")
        print(f"Quantidade: {insumo['quantidade']}")


def obter_producao_diaria(dados_sistema):
    """Obtém a produção diária ou utiliza o valor padrão."""

    producao = dados_sistema.get("producao_diaria_media")

    if producao is None:
        print(
            "\nProdução do módulo operacional ainda não disponível."
        )
        print(
            f"Utilizando produção padrão de "
            f"{PRODUCAO_DIARIA_PADRAO} veículos por dia."
        )

        return PRODUCAO_DIARIA_PADRAO

    return producao


def calcular_indicadores(insumos, producao_diaria):
    """Calcula custos, valores e cobertura dos estoques."""

    indicadores = []

    valor_total_estoque = 0
    custo_total_por_veiculo = 0

    for insumo in insumos:

        quantidade = insumo["quantidade"]
        valor_unitario = insumo["valor_unitario"]
        consumo_por_veiculo = insumo["consumo_por_veiculo"]

        valor_estoque = quantidade * valor_unitario

        consumo_diario = consumo_por_veiculo * producao_diaria

        custo_diario = consumo_diario * valor_unitario
        custo_semanal = custo_diario * DIAS_SEMANA
        custo_mensal = custo_diario * DIAS_MES
        custo_anual = custo_mensal * MESES_ANO

        custo_por_veiculo = consumo_por_veiculo * valor_unitario

        if consumo_diario > 0:
            cobertura = quantidade / consumo_diario
        else:
            cobertura = None

        if cobertura is None:
            situacao = "SEM CONSUMO PREVISTO"
        elif cobertura < DIAS_ALERTA_REPOSICAO:
            situacao = "REPOR"
        else:
            situacao = "ESTOQUE OK"

        indicadores.append({
            "codigo": insumo["codigo"],
            "nome": insumo["nome"],
            "quantidade": quantidade,
            "valor_estoque": valor_estoque,
            "consumo_diario": consumo_diario,
            "custo_diario": custo_diario,
            "custo_semanal": custo_semanal,
            "custo_mensal": custo_mensal,
            "custo_anual": custo_anual,
            "cobertura": cobertura,
            "situacao": situacao,
            "custo_por_veiculo": custo_por_veiculo
        })

        valor_total_estoque += valor_estoque
        custo_total_por_veiculo += custo_por_veiculo

    return {
        "indicadores": indicadores,
        "valor_total_estoque": valor_total_estoque,
        "custo_total_por_veiculo": custo_total_por_veiculo
    }


def atualizar_dados_sistema(dados_sistema, insumos):
    """Compartilha os dados do estoque com os demais módulos."""

    producao = obter_producao_diaria(dados_sistema)

    calculos = calcular_indicadores(insumos, producao)

    dados_sistema["insumos"] = insumos
    dados_sistema["custo_insumos_veiculo"] = (
        calculos["custo_total_por_veiculo"]
    )


def exibir_indicadores(insumos, dados_sistema):
    """Exibe os indicadores calculados do estoque."""

    print("\n========== INDICADORES DO ESTOQUE ==========")

    if not insumos:
        print("Nenhum insumo cadastrado.")
        return

    producao = obter_producao_diaria(dados_sistema)
    calculos = calcular_indicadores(insumos, producao)

    print(f"\nProdução diária utilizada: {producao}")

    print(
        f"Valor total do estoque: "
        f"{formatar_moeda(calculos['valor_total_estoque'])}"
    )

    print(
        f"Custo dos insumos por veículo: "
        f"{formatar_moeda(calculos['custo_total_por_veiculo'])}"
    )

    for item in calculos["indicadores"]:

        print(f"\n--- {item['nome']} ---")

        print(
            f"Valor em estoque: "
            f"{formatar_moeda(item['valor_estoque'])}"
        )

        print(f"Consumo diário: {item['consumo_diario']}")

        print(
            f"Custo diário: {formatar_moeda(item['custo_diario'])}"
        )

        print(
            f"Custo semanal: {formatar_moeda(item['custo_semanal'])}"
        )

        print(
            f"Custo mensal: {formatar_moeda(item['custo_mensal'])}"
        )

        print(
            f"Custo anual: {formatar_moeda(item['custo_anual'])}"
        )

        if item["cobertura"] is None:
            print("Cobertura: sem consumo previsto.")
        else:
            print(f"Cobertura: {item['cobertura']:.2f} dias")

        print(f"Situação: {item['situacao']}")


def gerar_relatorio_estoque(dados_sistema, formato):
    """Gera o relatório do estoque em TXT ou JSON."""

    insumos = dados_sistema.get("insumos", [])
    producao = obter_producao_diaria(dados_sistema)

    calculos = calcular_indicadores(insumos, producao)

    linhas = []

    for item in calculos["indicadores"]:

        if item["cobertura"] is None:
            cobertura = "Sem consumo previsto"
        else:
            cobertura = f"{item['cobertura']:.2f} dias"

        linhas.append(f"Insumo: {item['nome']}")
        linhas.append(f"Código: {item['codigo']}")
        linhas.append(f"Quantidade: {item['quantidade']}")
        linhas.append(
            f"Valor em estoque: {formatar_moeda(item['valor_estoque'])}"
        )
        linhas.append(
            f"Custo diário: {formatar_moeda(item['custo_diario'])}"
        )
        linhas.append(
            f"Custo semanal: {formatar_moeda(item['custo_semanal'])}"
        )
        linhas.append(
            f"Custo mensal: {formatar_moeda(item['custo_mensal'])}"
        )
        linhas.append(
            f"Custo anual: {formatar_moeda(item['custo_anual'])}"
        )
        linhas.append(f"Cobertura: {cobertura}")
        linhas.append(f"Situação: {item['situacao']}")
        linhas.append("-----------------------------------")

    secoes = [{
        "titulo": "Indicadores dos insumos",
        "linhas": linhas
    }]

    dados_relatorio = []

    for insumo in insumos:
        dados_relatorio.append({
            "codigo": insumo["codigo"],
            "nome": insumo["nome"],
            "data_fabricacao": insumo["data_fabricacao"].isoformat(),
            "fornecedor": insumo["fornecedor"],
            "quantidade": insumo["quantidade"],
            "valor_unitario": insumo["valor_unitario"],
            "consumo_por_veiculo": insumo["consumo_por_veiculo"]
        })

    resumo = {
        "producao_diaria_utilizada": producao,
        "valor_total_estoque": calculos["valor_total_estoque"],
        "custo_insumos_veiculo": calculos["custo_total_por_veiculo"]
    }

    cabecalho = criar_cabecalho(
        "Estoque",
        "Relatório de Estoque",
        ["Matheus", "Luka", "Bruno", "Henrique"]
    )

    salvar_relatorio(
        cabecalho,
        secoes,
        dados_relatorio,
        resumo,
        formato
    )

    print("\nRelatório gerado com sucesso!")


def menu(dados_sistema):
    """Apresenta as opções do módulo de estoque."""

    insumos = dados_sistema.setdefault("insumos", [])

    while True:

        print("\n========== MÓDULO DE ESTOQUE ==========")
        print(f"Insumos cadastrados: {len(insumos)}/{MINIMO_INSUMOS}")
        print("1 - Cadastrar novo insumo")
        print("2 - Listar insumos")
        print("3 - Pesquisar insumo")
        print("4 - Exibir indicadores")
        print("5 - Gerar relatório")
        print("0 - Voltar ao menu principal")

        opcao = ler_opcao(
            "Escolha uma opção: ",
            ["0", "1", "2", "3", "4", "5"]
        )

        if opcao == "1":
            cadastrar_insumo(insumos)
            atualizar_dados_sistema(dados_sistema, insumos)

        elif opcao == "2":
            listar_insumos(insumos)

        elif opcao == "3":
            pesquisar_insumo(insumos)

        elif opcao == "4":
            exibir_indicadores(insumos, dados_sistema)

        elif opcao == "5":

            if len(insumos) < MINIMO_INSUMOS:
                print(
                    f"\nCadastre pelo menos {MINIMO_INSUMOS} "
                    "insumos antes de gerar o relatório."
                )
                continue

            formato_opcao = ler_opcao(
                "Formato (1-TXT / 2-JSON): ",
                ["1", "2"]
            )

            formato = "txt" if formato_opcao == "1" else "json"

            try:
                gerar_relatorio_estoque(dados_sistema, formato)

            except ValueError as erro:
                print(f"Erro ao gerar relatório: {erro}")

        elif opcao == "0":
            atualizar_dados_sistema(dados_sistema, insumos)
            print("Voltando ao menu principal...")
            break


if __name__ == "__main__":
    dados_teste = {}
    menu(dados_teste)
