"""Parser de datas em linguagem natural."""
from datetime import datetime, timedelta
from dateutil import parser as date_parser
from dateutil.relativedelta import relativedelta
import re


def parse_date(text: str, reference_date: datetime = None) -> datetime:
    """
    Parse uma data em linguagem natural.
    
    Args:
        text: Texto contendo a data
        reference_date: Data de referência (padrão: hoje)
    
    Returns:
        datetime objeto com a data parseada
    
    Examples:
        parse_date("hoje") -> datetime de hoje
        parse_date("ontem") -> datetime de ontem
        parse_date("15/03") -> datetime de 15 de março do ano atual
        parse_date("15 de março") -> datetime de 15 de março do ano atual
    """
    if reference_date is None:
        reference_date = datetime.utcnow()
    
    text = text.lower().strip()
    
    # Hoje
    if any(word in text for word in ["hoje", "today"]):
        return reference_date.replace(hour=0, minute=0, second=0, microsecond=0)
    
    # Ontem
    if any(word in text for word in ["ontem", "yesterday"]):
        return (reference_date - timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)
    
    # Amanhã
    if any(word in text for word in ["amanhã", "amanha", "tomorrow"]):
        return (reference_date + timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)
    
    # Padrão DD/MM ou DD/MM/YYYY
    date_pattern = r'(\d{1,2})[/-](\d{1,2})(?:[/-](\d{2,4}))?'
    match = re.search(date_pattern, text)
    if match:
        day = int(match.group(1))
        month = int(match.group(2))
        year = int(match.group(3)) if match.group(3) else reference_date.year
        if year < 100:
            year += 2000
        try:
            return datetime(year, month, day)
        except ValueError:
            pass
    
    # Padrão "DD de Mês"
    month_names = {
        "janeiro": 1, "fevereiro": 2, "março": 3, "marco": 3,
        "abril": 4, "maio": 5, "junho": 6,
        "julho": 7, "agosto": 8, "setembro": 9,
        "outubro": 10, "novembro": 11, "dezembro": 12
    }
    
    for month_name, month_num in month_names.items():
        pattern = r'(\d{1,2})\s+de\s+' + month_name
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            day = int(match.group(1))
            year = reference_date.year
            try:
                return datetime(year, month_num, day)
            except ValueError:
                pass
    
    # Tentar parser genérico do dateutil
    try:
        parsed = date_parser.parse(text, default=reference_date)
        return parsed.replace(hour=0, minute=0, second=0, microsecond=0)
    except (ValueError, TypeError):
        pass
    
    # Se não conseguir parsear, retorna a data de referência
    return reference_date.replace(hour=0, minute=0, second=0, microsecond=0)


def extract_date_from_text(text: str) -> tuple[datetime | None, str]:
    """
    Extrai uma data do texto e retorna a data e o texto sem a data.
    
    Returns:
        Tupla (data, texto_sem_data)
    """
    # Padrões comuns de data
    patterns = [
        r'\b(hoje|ontem|amanhã|amanha)\b',
        r'\b(\d{1,2})[/-](\d{1,2})(?:[/-](\d{2,4}))?\b',
        r'\b(\d{1,2})\s+de\s+(janeiro|fevereiro|março|marco|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro)\b',
    ]
    
    date_text = None
    cleaned_text = text
    
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            date_text = match.group(0)
            cleaned_text = re.sub(pattern, "", text, flags=re.IGNORECASE).strip()
            break
    
    if date_text:
        parsed_date = parse_date(date_text)
        return parsed_date, cleaned_text
    
    return None, text

