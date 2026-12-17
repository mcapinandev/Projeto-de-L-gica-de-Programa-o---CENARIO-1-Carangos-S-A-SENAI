
"""
Projeto: Carangos S/A
Integrantes: Matheus, Luka, Bruno, Henrique
Logica de programação

Arquivo responsável por armazenar as constantes do sistema.
"""

from pathlib import Path

# DADOS DA EMPRESA
EMPRESA = "Carangos S/A"

# DIAS DE OPERAÇÃO
DIAS_SEMANA = 6
DIAS_MES = 25
MESES_ANO = 12

# CAPACIDADE DE PRODUÇÃO
CAPACIDADE_DOIS_TURNOS = 500
PERCENTUAL_TERCEIRO_TURNO = 0.40

CAPACIDADE_MENSAL_POR_TURNO = {
    "manha": CAPACIDADE_DOIS_TURNOS / 2,
    "tarde": CAPACIDADE_DOIS_TURNOS / 2,
    "noite": CAPACIDADE_DOIS_TURNOS * PERCENTUAL_TERCEIRO_TURNO
}

CAPACIDADE_MENSAL_TOTAL = sum(CAPACIDADE_MENSAL_POR_TURNO.values())

# CAPACIDADES DIÁRIAS
CAPACIDADE_POR_TURNO = {
    turno: capacidade / DIAS_MES
    for turno, capacidade in CAPACIDADE_MENSAL_POR_TURNO.items()
}

CAPACIDADE_DIARIA = sum(CAPACIDADE_POR_TURNO.values())

# CAPACIDADES SEMANAIS E ANUAIS
CAPACIDADE_SEMANAL_POR_TURNO = {
    turno: capacidade * DIAS_SEMANA
    for turno, capacidade in CAPACIDADE_POR_TURNO.items()
}

CAPACIDADE_ANUAL_POR_TURNO = {
    turno: capacidade * MESES_ANO
    for turno, capacidade in CAPACIDADE_MENSAL_POR_TURNO.items()
}

# MÓDULO DE ESTOQUE
MINIMO_INSUMOS = 10
DIAS_ALERTA_REPOSICAO = 6
PRODUCAO_DIARIA_PADRAO = CAPACIDADE_DIARIA

# MÓDULO FINANCEIRO
MARGEM_LUCRO = 0.50

# MÓDULO DE RECURSOS HUMANOS
MINIMO_FUNCIONARIOS = 5
HORAS_PADRAO_MES = 160
HORAS_MAXIMAS_MES = 300
DEDUCAO_DEPENDENTE_IR = 190.00
ACRESCIMO_HORA_EXTRA = 0.50

VALORES_HORA_CARGOS = {
    "Operário": 20.00,
    "Supervisor": 45.00,
    "Gerente": 70.00,
    "Diretor": 100.00
}

CARGOS_COM_HORA_EXTRA = ["Operário", "Supervisor"]

# INSS PROGRESSIVO
# Cada alíquota incide somente sobre a parte do salário dentro da faixa.
FAIXAS_INSS = [
    (1500.00, 0.075),
    (3000.00, 0.09),
    (4500.00, 0.12),
    (8000.00, 0.14)
]

TETO_DESCONTO_INSS = 917.50

# IRRF
# Cada faixa possui limite, alíquota e parcela a deduzir.
FAIXAS_IRRF = [
    (2500.00, 0.00, 0.00),
    (3500.00, 0.075, 187.50),
    (4500.00, 0.15, 450.00),
    (5500.00, 0.225, 787.50),
    (float("inf"), 0.275, 1062.50)
]

# RELATÓRIOS
PASTA_RELATORIOS = Path("relatorios")

# TURNOS
TURNOS = ["manha", "tarde", "noite"]

NOMES_TURNOS = {
    "manha": "Manhã",
    "tarde": "Tarde",
    "noite": "Noite"
}
