"""Padrões regex e regras para NLP."""
import re
from typing import Dict, List


# Palavras-chave para intenções
INTENT_KEYWORDS = {
    "REGISTRAR_RECEITA": [
        "recebi", "ganhei", "entrou", "salário", "salario", "renda",
        "receita", "pagamento", "depósito", "deposito"
    ],
    "REGISTRAR_DESPESA": [
        "gastei", "comprei", "paguei", "despesa", "gasto", "compra",
        "paguei", "saída", "saida", "débito", "debito"
    ],
    "CONSULTAR_SALDO": [
        "saldo", "quanto tenho", "quanto sobra", "quanto tem",
        "disponível", "disponivel", "dinheiro"
    ],
    "CONSULTAR_GASTOS": [
        "quanto gastei", "gastos", "despesas", "compras",
        "gastos do mês", "gastos do mes"
    ],
    "CONSULTAR_RECEITAS": [
        "quanto recebi", "receitas", "entradas",
        "receitas do mês", "receitas do mes"
    ],
    "GERAR_RELATORIO": [
        "relatório", "relatorio", "resumo", "balanço", "balanco",
        "extrato", "resumo mensal"
    ],
}


# Padrões para categorias
CATEGORIA_PATTERNS = {
    "alimentacao": [
        r"comida", r"alimentação", r"alimentacao", r"restaurante",
        r"lanche", r"supermercado", r"mercado", r"padaria"
    ],
    "transporte": [
        r"transporte", r"uber", r"táxi", r"taxi", r"gasolina",
        r"combustível", r"combustivel", r"ônibus", r"onibus"
    ],
    "moradia": [
        r"aluguel", r"moradia", r"casa", r"apartamento", r"condomínio",
        r"condominio", r"luz", r"água", r"agua", r"energia"
    ],
    "lazer": [
        r"lazer", r"cinema", r"show", r"festa", r"viagem", r"passeio"
    ],
    "saude": [
        r"saúde", r"saude", r"médico", r"medico", r"farmácia", r"farmacia",
        r"hospital", r"plano de saúde"
    ],
    "educacao": [
        r"educação", r"educacao", r"curso", r"escola", r"faculdade",
        r"livro", r"material"
    ],
    "vestuario": [
        r"roupa", r"vestuário", r"vestuario", r"calçado", r"calcado",
        r"sapato", r"camisa"
    ],
    "tecnologia": [
        r"tecnologia", r"computador", r"notebook", r"celular", r"smartphone",
        r"tablet", r"software", r"hardware"
    ],
    "contas": [
        r"conta", r"internet", r"telefone", r"tv", r"streaming",
        r"netflix", r"spotify"
    ],
}


# Padrões para formas de pagamento
FORMA_PAGAMENTO_PATTERNS = {
    "credito": [
        r"crédito", r"credito", r"cartão de crédito", r"cartao de credito",
        r"cartão crédito", r"cartao credito"
    ],
    "debito": [
        r"débito", r"debito", r"cartão de débito", r"cartao de debito",
        r"cartão débito", r"cartao debito"
    ],
    "pix": [
        r"pix", r"transferência", r"transferencia"
    ],
    "dinheiro": [
        r"dinheiro", r"espécie", r"especie", r"em mãos", r"em maos"
    ],
}


# Padrões para cartões
CARTAO_PATTERNS = [
    r"nubank", r"inter", r"itau", r"bradesco", r"banco do brasil",
    r"bb", r"santander", r"caixa", r"cartão", r"cartao"
]


# Padrões para parcelas
PARCELA_PATTERNS = [
    r"(\d+)\s*x\s*",  # "10x"
    r"(\d+)\s*vezes",  # "10 vezes"
    r"parcelado\s+em\s+(\d+)",  # "parcelado em 10"
    r"(\d+)\s*parcelas",  # "10 parcelas"
]


def detectar_categoria(texto: str) -> str | None:
    """
    Detecta a categoria do texto.
    
    Returns:
        Nome da categoria ou None
    """
    texto_lower = texto.lower()
    
    for categoria, patterns in CATEGORIA_PATTERNS.items():
        for pattern in patterns:
            if re.search(pattern, texto_lower, re.IGNORECASE):
                return categoria
    
    return None


def detectar_forma_pagamento(texto: str) -> str | None:
    """
    Detecta a forma de pagamento do texto.
    
    Returns:
        Forma de pagamento ou None
    """
    texto_lower = texto.lower()
    
    for forma, patterns in FORMA_PAGAMENTO_PATTERNS.items():
        for pattern in patterns:
            if re.search(pattern, texto_lower, re.IGNORECASE):
                return forma
    
    return None


def detectar_cartao(texto: str) -> str | None:
    """
    Detecta o nome do cartão no texto.
    
    Returns:
        Nome do cartão ou None
    """
    texto_lower = texto.lower()
    
    for pattern in CARTAO_PATTERNS:
        match = re.search(pattern, texto_lower, re.IGNORECASE)
        if match:
            return match.group(0)
    
    return None


def detectar_parcelas(texto: str) -> int | None:
    """
    Detecta o número de parcelas no texto.
    
    Returns:
        Número de parcelas ou None
    """
    texto_lower = texto.lower()
    
    for pattern in PARCELA_PATTERNS:
        match = re.search(pattern, texto_lower, re.IGNORECASE)
        if match:
            try:
                return int(match.group(1))
            except (ValueError, IndexError):
                continue
    
    return None

