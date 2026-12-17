
"""
Carangos S/A
Integrantes: preencher com os nomes do grupo
Turma: preencher | Data: preencher

Modelo centralizado para geração de relatórios TXT e JSON.
"""

import json
from datetime import datetime
from config import EMPRESA, PASTA_RELATORIOS


def criar_cabecalho(modulo, titulo, autores):
    """Cria as informações principais do relatório."""
    return {
        "empresa": EMPRESA,
        "modulo": modulo,
        "titulo": titulo,
        "gerado_em": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "autores": autores
    }


def gerar_txt(cabecalho, secoes):
    """Gera um relatório no formato TXT."""
    PASTA_RELATORIOS.mkdir(parents=True, exist_ok=True)

    data_arquivo = datetime.now().strftime("%Y%m%d_%H%M%S")
    nome_arquivo = (
        f"{cabecalho['modulo']}_{data_arquivo}.txt"
    )
    caminho = PASTA_RELATORIOS / nome_arquivo

    with open(caminho, "w", encoding="utf-8") as arquivo:
        arquivo.write("=" * 60 + "\n")
        arquivo.write(
            f"{cabecalho['empresa']} - RELATÓRIO "
            f"{cabecalho['modulo'].upper()}\n"
        )
        arquivo.write(f"Título: {cabecalho['titulo']}\n")
        arquivo.write(f"Gerado em: {cabecalho['gerado_em']}\n")
        arquivo.write(
            f"Autor(es): {', '.join(cabecalho['autores'])}\n"
        )
        arquivo.write("=" * 60 + "\n\n")

        for indice, secao in enumerate(secoes, start=1):
            arquivo.write(f"[{indice}] {secao['titulo']}\n")

            for linha in secao["linhas"]:
                arquivo.write(f"{linha}\n")

            arquivo.write("\n")

        arquivo.write("=" * 60 + "\n")

    return caminho


def gerar_json(cabecalho, dados, resumo):
    """Gera um relatório no formato JSON."""
    PASTA_RELATORIOS.mkdir(parents=True, exist_ok=True)

    data_arquivo = datetime.now().strftime("%Y%m%d_%H%M%S")
    nome_arquivo = (
        f"{cabecalho['modulo']}_{data_arquivo}.json"
    )
    caminho = PASTA_RELATORIOS / nome_arquivo

    relatorio = {
        **cabecalho,
        "dados": dados,
        "resumo": resumo
    }

    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(
            relatorio,
            arquivo,
            indent=4,
            ensure_ascii=False
        )

    return caminho


def salvar_relatorio(cabecalho, secoes, dados, resumo, formato):
    """Escolhe o formato e chama a função de geração correspondente."""
    formato = formato.lower().strip()

    if formato == "txt":
        return gerar_txt(cabecalho, secoes)

    elif formato == "json":
        return gerar_json(cabecalho, dados, resumo)

    else:
        raise ValueError("Formato inválido. Escolha TXT ou JSON.")


if __name__ == "__main__":
    try:
        cabecalho = criar_cabecalho(
            "teste",
            "Relatório de demonstração",
            ["Integrantes do grupo"]
        )

        secoes = [
            {
                "titulo": "EXEMPLO",
                "linhas": [
                    "Este é um relatório de teste.",
                    "Arquivo gerado pelo modelo central."
                ]
            }
        ]

        caminho = salvar_relatorio(
            cabecalho,
            secoes,
            {"produto": "Pneu", "quantidade": 100},
            {"total_itens": 1},
            "txt"
        )

        print(f"Relatório gerado com sucesso: {caminho}")

    except (OSError, ValueError, KeyError) as erro:
        print(f"Não foi possível gerar o relatório: {erro}")
