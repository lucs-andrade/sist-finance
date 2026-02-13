"""Modelo de Despesa."""
from decimal import Decimal
from datetime import datetime
from sqlalchemy import Column, Numeric, String, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from models.base import BaseModel


class Despesa(BaseModel):
    """Modelo de despesa."""
    
    __tablename__ = "despesas"
    
    valor = Column(Numeric(10, 2), nullable=False)
    descricao = Column(String(255), nullable=True)
    categoria_id = Column(ForeignKey("categorias.id"), nullable=False, index=True)
    forma_pagamento = Column(String(20), nullable=False)  # credito, debito, pix, dinheiro
    cartao_id = Column(ForeignKey("cartoes.id"), nullable=True, index=True)
    data = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    is_parcelada = Column(Boolean, default=False, nullable=False)
    
    # Relacionamentos
    categoria = relationship("Categoria", back_populates="despesas")
    cartao = relationship("Cartao", back_populates="despesas")
    parcelamentos = relationship("Parcelamento", back_populates="despesa", cascade="all, delete-orphan")
    saldos = relationship("Saldo", back_populates="ultima_despesa")
    
    def __repr__(self) -> str:
        return f"<Despesa(id={self.id}, valor={self.valor}, categoria_id={self.categoria_id})>"

