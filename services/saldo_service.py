"""Serviço de gerenciamento de saldo."""
from decimal import Decimal
from datetime import datetime
from sqlalchemy.orm import Session
from models.saldo import Saldo
from repositories.base_repository import BaseRepository


class SaldoRepository(BaseRepository[Saldo]):
    """Repository para operações com saldo."""
    
    def __init__(self, db: Session):
        super().__init__(Saldo, db)
    
    def get_atual(self) -> Saldo:
        """Retorna o saldo atual (cria se não existir)."""
        saldo = self.db.query(self.model).order_by(self.model.id.desc()).first()
        if not saldo:
            saldo = self.model(valor_atual=Decimal("0.00"))
            self.db.add(saldo)
            self.db.commit()
            self.db.refresh(saldo)
        return saldo


class SaldoService:
    """Serviço para gerenciamento de saldo."""
    
    def __init__(self, db: Session):
        self.db = db
        self.repository = SaldoRepository(db)
    
    def get_saldo_atual(self) -> Decimal:
        """Retorna o saldo atual."""
        saldo = self.repository.get_atual()
        return saldo.valor_atual
    
    def adicionar_receita(self, valor: Decimal, receita_id: int) -> Saldo:
        """Adiciona uma receita ao saldo."""
        saldo = self.repository.get_atual()
        saldo.valor_atual += valor
        saldo.ultima_receita_id = receita_id
        saldo.data_atualizacao = datetime.utcnow()
        return self.repository.update(saldo)
    
    def subtrair_despesa(self, valor: Decimal, despesa_id: int, forma_pagamento: str) -> Saldo:
        """
        Subtrai uma despesa do saldo.
        
        Nota: Apenas subtrai se for débito, PIX ou dinheiro.
        Compras no crédito não alteram o saldo imediatamente.
        """
        if forma_pagamento in ["credito"]:
            # Compras no crédito não alteram o saldo imediatamente
            return self.repository.get_atual()
        
        saldo = self.repository.get_atual()
        saldo.valor_atual -= valor
        saldo.ultima_despesa_id = despesa_id
        saldo.data_atualizacao = datetime.utcnow()
        return self.repository.update(saldo)
    
    def recalcular_saldo(self, receitas_total: Decimal, despesas_total: Decimal) -> Saldo:
        """Recalcula o saldo baseado em receitas e despesas totais."""
        saldo = self.repository.get_atual()
        novo_saldo = receitas_total - despesas_total
        saldo.valor_atual = novo_saldo
        saldo.data_atualizacao = datetime.utcnow()
        return self.repository.update(saldo)

