"""Validadores de dados."""
from decimal import Decimal, InvalidOperation
from datetime import datetime
from typing import Optional


def validate_currency(value: Decimal | float | str) -> Decimal:
    """
    Valida e converte um valor para Decimal.
    
    Args:
        value: Valor a validar
    
    Returns:
        Decimal validado
    
    Raises:
        ValueError: Se o valor for inválido
    """
    if isinstance(value, Decimal):
        if value < 0:
            raise ValueError("Valor não pode ser negativo")
        return value
    
    if isinstance(value, (int, float)):
        if value < 0:
            raise ValueError("Valor não pode ser negativo")
        return Decimal(str(value))
    
    if isinstance(value, str):
        try:
            decimal_value = Decimal(value.replace(",", "."))
            if decimal_value < 0:
                raise ValueError("Valor não pode ser negativo")
            return decimal_value
        except (ValueError, InvalidOperation):
            raise ValueError(f"Valor inválido: {value}")
    
    raise ValueError(f"Tipo de valor não suportado: {type(value)}")


def validate_date(date: datetime | str) -> datetime:
    """
    Valida e converte uma data.
    
    Args:
        date: Data a validar
    
    Returns:
        datetime validado
    
    Raises:
        ValueError: Se a data for inválida
    """
    if isinstance(date, datetime):
        return date
    
    if isinstance(date, str):
        try:
            from dateutil import parser
            return parser.parse(date)
        except ValueError:
            raise ValueError(f"Data inválida: {date}")
    
    raise ValueError(f"Tipo de data não suportado: {type(date)}")

