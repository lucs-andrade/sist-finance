"""Extrator de entidades do texto."""
from decimal import Decimal
from datetime import datetime
from typing import Dict, Optional
from utils.currency_parser import parse_currency, extract_currency_from_text
from utils.date_parser import parse_date, extract_date_from_text
from nlp.patterns import (
    detectar_categoria,
    detectar_forma_pagamento,
    detectar_cartao,
    detectar_parcelas
)


class EntityExtractor:
    """Extrai entidades (valores, datas, categorias, etc.) do texto."""
    
    def extract(self, text: str) -> Dict:
        """
        Extrai todas as entidades do texto.
        
        Args:
            text: Texto do usuário
        
        Returns:
            Dicionário com entidades extraídas
        """
        entities = {
            "valor": None,
            "data": None,
            "categoria": None,
            "forma_pagamento": None,
            "cartao": None,
            "parcelas": None,
            "descricao": None,
        }
        
        # Extrai valor
        valor, text_sem_valor = extract_currency_from_text(text)
        entities["valor"] = valor
        
        # Extrai data
        data, text_sem_data = extract_date_from_text(text_sem_valor)
        entities["data"] = data
        
        # Extrai categoria
        categoria = detectar_categoria(text)
        entities["categoria"] = categoria
        
        # Extrai forma de pagamento
        forma_pagamento = detectar_forma_pagamento(text)
        entities["forma_pagamento"] = forma_pagamento
        
        # Extrai cartão
        cartao = detectar_cartao(text)
        entities["cartao"] = cartao
        
        # Extrai parcelas
        parcelas = detectar_parcelas(text)
        entities["parcelas"] = parcelas
        
        # Descrição é o texto restante
        entities["descricao"] = text_sem_data.strip() if text_sem_data else text.strip()
        
        return entities

