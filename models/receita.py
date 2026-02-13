"""Modelo de Receita."""
from decimal import Decimal
from datetime import datetime
from sqlalchemy import Column, Numeric, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from models.base import BaseModel


class Receita(BaseModel):
    """Modelo de receita."""
    
    __tablename__ = "receitas"
    
    valor = Column(Numeric(10, 2), nullable=False)
    descricao = Column(String(255), nullable=True)
    data = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    tipo = Column(String(50), nullable=False)  # salario, extra, renda_pontual
    
    # Relacionamentos
    saldos = relationship("Saldo", back_populates="ultima_receita")
    
    def __repr__(self) -> str:
        return f"<Receita(id={self.id}, valor={self.valor}, tipo='{self.tipo}')>"

