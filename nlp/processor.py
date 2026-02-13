"""Processador NLP principal."""
from typing import Dict, Optional
from nlp.intent_classifier import IntentClassifier
from nlp.entity_extractor import EntityExtractor


class NLPProcessor:
    """Processador principal de linguagem natural."""
    
    def __init__(self):
        self.intent_classifier = IntentClassifier()
        self.entity_extractor = EntityExtractor()
    
    def process(self, text: str) -> Dict:
        """
        Processa o texto e retorna intenção e entidades.
        
        Args:
            text: Texto do usuário
        
        Returns:
            Dicionário com 'intent' e 'entities'
        """
        intent = self.intent_classifier.classify(text)
        entities = self.entity_extractor.extract(text)
        
        return {
            "intent": intent,
            "entities": entities,
            "original_text": text
        }

