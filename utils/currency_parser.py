"""Parser de valores monetários em linguagem natural."""
from decimal import Decimal, InvalidOperation
import re


# Mapeamento de números por extenso (básico)
NUMBERS_WORDS = {
    "zero": 0, "um": 1, "dois": 2, "três": 3, "tres": 3, "quatro": 4,
    "cinco": 5, "seis": 6, "sete": 7, "oito": 8, "nove": 9, "dez": 10,
    "onze": 11, "doze": 12, "treze": 13, "catorze": 14, "quinze": 15,
    "dezesseis": 16, "dezessete": 17, "dezoito": 18, "dezenove": 19,
    "vinte": 20, "trinta": 30, "quarenta": 40, "cinquenta": 50,
    "sessenta": 60, "setenta": 70, "oitenta": 80, "noventa": 90,
    "cem": 100, "cento": 100, "duzentos": 200, "trezentos": 300,
    "quatrocentos": 400, "quinhentos": 500, "seiscentos": 600,
    "setecentos": 700, "oitocentos": 800, "novecentos": 900,
    "mil": 1000
}


def parse_currency(text: str) -> Decimal | None:
    """
    Parse um valor monetário do texto.
    
    Args:
        text: Texto contendo o valor
    
    Returns:
        Decimal com o valor ou None se não encontrar
    
    Examples:
        parse_currency("50 reais") -> Decimal("50.00")
        parse_currency("R$ 50,00") -> Decimal("50.00")
        parse_currency("cinquenta reais") -> Decimal("50.00")
    """
    if not text:
        return None
    
    text = text.lower().strip()
    
    # Padrão: R$ 50,00 ou R$ 50.00
    pattern1 = r'r\$\s*(\d{1,3}(?:\.\d{3})*(?:,\d{2})?|\d+(?:,\d{2})?)'
    match = re.search(pattern1, text)
    if match:
        value_str = match.group(1).replace(".", "").replace(",", ".")
        try:
            return Decimal(value_str)
        except InvalidOperation:
            pass
    
    # Padrão: 50 reais, 50,00 reais, 50.00 reais
    pattern2 = r'(\d{1,3}(?:\.\d{3})*(?:,\d{2})?|\d+(?:,\d{2})?)\s*(?:reais?|r\$)'
    match = re.search(pattern2, text)
    if match:
        value_str = match.group(1).replace(".", "").replace(",", ".")
        try:
            return Decimal(value_str)
        except InvalidOperation:
            pass
    
    # Padrão: apenas número (50, 50.00, 50,00)
    pattern3 = r'\b(\d{1,3}(?:\.\d{3})*(?:,\d{2})?|\d+(?:,\d{2})?)\b'
    match = re.search(pattern3, text)
    if match:
        value_str = match.group(1).replace(".", "").replace(",", ".")
        try:
            return Decimal(value_str)
        except InvalidOperation:
            pass
    
    # Tentar parsear números por extenso (básico)
    # Exemplo: "cinquenta reais" -> 50
    words = text.split()
    number_words = []
    for word in words:
        if word in NUMBERS_WORDS:
            number_words.append(NUMBERS_WORDS[word])
        elif word in ["reais", "real", "r$"]:
            break
    
    if number_words:
        # Soma simples (não trata "vinte e cinco", apenas "vinte" + "cinco")
        total = sum(number_words)
        return Decimal(str(total))
    
    return None


def extract_currency_from_text(text: str) -> tuple[Decimal | None, str]:
    """
    Extrai um valor monetário do texto e retorna o valor e o texto sem o valor.
    
    Returns:
        Tupla (valor, texto_sem_valor)
    """
    # Padrões de valores monetários
    patterns = [
        r'r\$\s*(\d{1,3}(?:\.\d{3})*(?:,\d{2})?|\d+(?:,\d{2})?)',
        r'(\d{1,3}(?:\.\d{3})*(?:,\d{2})?|\d+(?:,\d{2})?)\s*(?:reais?|r\$)',
        r'\b(\d{1,3}(?:\.\d{3})*(?:,\d{2})?|\d+(?:,\d{2})?)\b',
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            value_str = match.group(1).replace(".", "").replace(",", ".")
            try:
                value = Decimal(value_str)
                cleaned_text = re.sub(pattern, "", text, flags=re.IGNORECASE).strip()
                return value, cleaned_text
            except InvalidOperation:
                continue
    
    return None, text

