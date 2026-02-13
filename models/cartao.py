"""Modelo de Cartão."""
from decimal import Decimal
from sqlalchemy import Column, String, Numeric, Boolean
from sqlalchemy.orm import relationship
from models.base import BaseModel


class Cartao(BaseModel):
    """Modelo de cartão de crédito/débito."""
    
    __tablename__ = "cartoes"
    
    nome = Column(String(100), nullable=False, index=True)
    tipo = Column(String(20), nullable=False)  # credito, debito
    limite = Column(Numeric(10, 2), nullable=True)  # Apenas para crédito
    ativo = Column(Boolean, default=True, nullable=False)
    
    # Relacionamentos
    despesas = relationship("Despesa", back_populates="cartao")
    
    def __repr__(self) -> str:
        return f"<Cartao(id={self.id}, nome='{self.nome}', tipo='{self.tipo}')>"

