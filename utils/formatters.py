"""Formatadores de saída."""
from decimal import Decimal
from datetime import datetime
from typing import Optional


def format_currency(value: Decimal | float) -> str:
    """
    Formata um valor monetário para exibição.
    
    Args:
        value: Valor a formatar
    
    Returns:
        String formatada (ex: "R$ 50,00")
    """
    if isinstance(value, float):
        value = Decimal(str(value))
    
    return f"R$ {value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def format_date(date: datetime, format: str = "%d/%m/%Y") -> str:
    """
    Formata uma data para exibição.
    
    Args:
        date: Data a formatar
        format: Formato desejado
    
    Returns:
        String formatada
    """
    return date.strftime(format)


def format_datetime(date: datetime, format: str = "%d/%m/%Y %H:%M") -> str:
    """
    Formata uma data e hora para exibição.
    
    Args:
        date: Data e hora a formatar
        format: Formato desejado
    
    Returns:
        String formatada
    """
    return date.strftime(format)

