"""Repository de Receita."""
from typing import List, Optional
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import and_
from models.receita import Receita
from repositories.base_repository import BaseRepository


class ReceitaRepository(BaseRepository[Receita]):
    """Repository para operações com receitas."""
    
    def __init__(self, db: Session):
        super().__init__(Receita, db)
    
    def get_by_period(
        self, 
        start_date: datetime, 
        end_date: datetime,
        skip: int = 0,
        limit: int = 100
    ) -> List[Receita]:
        """Busca receitas por período."""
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
        """Calcula o total de receitas no período."""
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

