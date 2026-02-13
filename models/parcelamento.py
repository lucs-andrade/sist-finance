"""Modelo de Parcelamento."""
from decimal import Decimal
from datetime import datetime
from sqlalchemy import Column, Integer, Numeric, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from models.base import BaseModel


class Parcelamento(BaseModel):
    """Modelo de parcelamento de despesa."""
    
    __tablename__ = "parcelamentos"
    
    despesa_id = Column(ForeignKey("despesas.id"), nullable=False, index=True)
    numero_parcela = Column(Integer, nullable=False)
    total_parcelas = Column(Integer, nullable=False)
    valor_parcela = Column(Numeric(10, 2), nullable=False)
    data_vencimento = Column(DateTime, nullable=False, index=True)
    pago = Column(Boolean, default=False, nullable=False)
    data_pagamento = Column(DateTime, nullable=True)
    
    # Relacionamentos
    despesa = relationship("Despesa", back_populates="parcelamentos")
    
    def __repr__(self) -> str:
        return f"<Parcelamento(id={self.id}, despesa_id={self.despesa_id}, parcela={self.numero_parcela}/{self.total_parcelas})>"

