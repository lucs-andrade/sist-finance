"""Modelo de Categoria."""
from sqlalchemy import Column, String, Text
from sqlalchemy.orm import relationship
from models.base import BaseModel


class Categoria(BaseModel):
    """Modelo de categoria de despesa."""
    
    __tablename__ = "categorias"
    
    nome = Column(String(100), unique=True, nullable=False, index=True)
    descricao = Column(Text, nullable=True)
    
    # Relacionamentos
    despesas = relationship("Despesa", back_populates="categoria")
    
    def __repr__(self) -> str:
        return f"<Categoria(id={self.id}, nome='{self.nome}')>"

