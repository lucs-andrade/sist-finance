"""Repository de Despesa."""
from typing import List, Optional
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import and_
from models.despesa import Despesa
from repositories.base_repository import BaseRepository


class DespesaRepository(BaseRepository[Despesa]):
    """Repository para operações com despesas."""
    
    def __init__(self, db: Session):
        super().__init__(Despesa, db)
    
    def get_by_period(
        self,
        start_date: datetime,
        end_date: datetime,
        skip: int = 0,
        limit: int = 100
    ) -> List[Despesa]:
        """Busca despesas por período."""
        return (
            self.db.query(self.model)
            .filter(
                and_(
                    self.model.data >= start_date,
                    self.model.data <= end_date
                )
            )
            .order_by(self.model.data.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )
    
    def get_total_by_period(
        self,
        start_date: datetime,
        end_date: datetime
    ) -> float:
        """Calcula o total de despesas no período."""
        result = (
            self.db.query(self.model)
            .filter(
                and_(
                    self.model.data >= start_date,
                    self.model.data <= end_date
                )
            )
            .with_entities(
                self.db.func.sum(self.model.valor)
            )
            .scalar()
        )
        return float(result) if result else 0.0
    
    def get_by_categoria(
        self,
        categoria_id: int,
        start_date: datetime,
        end_date: datetime
    ) -> List[Despesa]:
        """Busca despesas por categoria no período."""
        return (
            self.db.query(self.model)
            .filter(
                and_(
                    self.model.categoria_id == categoria_id,
                    self.model.data >= start_date,
                    self.model.data <= end_date
                )
            )
            .all()
        )
    
    def get_by_cartao(
        self,
        cartao_id: int,
        start_date: datetime,
        end_date: datetime
    ) -> List[Despesa]:
        """Busca despesas por cartão no período."""
        return (
            self.db.query(self.model)
            .filter(
                and_(
                    self.model.cartao_id == cartao_id,
                    self.model.data >= start_date,
                    self.model.data <= end_date
                )
            )
            .all()
        )

