"""Modelo de Saldo."""
from decimal import Decimal
from datetime import datetime
from sqlalchemy import Column, Numeric, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from models.base import BaseModel


class Saldo(BaseModel):
    """Modelo de saldo atual."""
    
    __tablename__ = "saldos"
    
    valor_atual = Column(Numeric(10, 2), nullable=False, default=Decimal("0.00"))
    data_atualizacao = Column(DateTime, default=datetime.utcnow, nullable=False)
    ultima_receita_id = Column(ForeignKey("receitas.id"), nullable=True)
    ultima_despesa_id = Column(ForeignKey("despesas.id"), nullable=True)
    
    # Relacionamentos
    ultima_receita = relationship("Receita", back_populates="saldos", foreign_keys=[ultima_receita_id])
    ultima_despesa = relationship("Despesa", back_populates="saldos", foreign_keys=[ultima_despesa_id])
    
    def __repr__(self) -> str:
        return f"<Saldo(id={self.id}, valor_atual={self.valor_atual})>"

