"""Repository de Parcelamento."""
from typing import List, Optional
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import and_
from models.parcelamento import Parcelamento
from repositories.base_repository import BaseRepository


class ParcelamentoRepository(BaseRepository[Parcelamento]):
    """Repository para operações com parcelamentos."""
    
    def __init__(self, db: Session):
        super().__init__(Parcelamento, db)
    
    def get_by_despesa(self, despesa_id: int) -> List[Parcelamento]:
        """Busca parcelamentos de uma despesa."""
        return (
            self.db.query(self.model)
            .filter(self.model.despesa_id == despesa_id)
            .order_by(self.model.numero_parcela)
            .all()
        )
    
    def get_ativos(self) -> List[Parcelamento]:
        """Busca parcelamentos não pagos."""
        return (
            self.db.query(self.model)
            .filter(self.model.pago == False)
            .order_by(self.model.data_vencimento)
            .all()
        )
    
    def get_vencendo_em(self, dias: int = 7) -> List[Parcelamento]:
        """Busca parcelamentos vencendo nos próximos N dias."""
        hoje = datetime.utcnow()
        data_limite = datetime(hoje.year, hoje.month, hoje.day + dias)
        
        return (
            self.db.query(self.model)
            .filter(
                and_(
                    self.model.pago == False,
                    self.model.data_vencimento >= hoje,
                    self.model.data_vencimento <= data_limite
                )
            )
            .order_by(self.model.data_vencimento)
            .all()
        )

