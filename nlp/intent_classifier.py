"""Classificador de intenções."""
from typing import Optional
from nlp.patterns import INTENT_KEYWORDS


class IntentClassifier:
    """Classifica a intenção do usuário a partir do texto."""
    
    def __init__(self):
        self.keywords = INTENT_KEYWORDS
    
    def classify(self, text: str) -> Optional[str]:
        """
        Classifica a intenção do texto.
        
        Args:
            text: Texto do usuário
        
        Returns:
            Intenção detectada ou None
        """
        text_lower = text.lower()
        
        # Conta ocorrências de palavras-chave para cada intenção
        scores = {}
        for intent, keywords in self.keywords.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            if score > 0:
                scores[intent] = score
        
        if not scores:
            return None
        
        # Retorna a intenção com maior score
        return max(scores.items(), key=lambda x: x[1])[0]

