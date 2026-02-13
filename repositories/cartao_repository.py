"""Repository de Cartão."""
from typing import List, Optional
from sqlalchemy.orm import Session
from models.cartao import Cartao
from repositories.base_repository import BaseRepository


class CartaoRepository(BaseRepository[Cartao]):
    """Repository para operações com cartões."""
    
    def __init__(self, db: Session):
        super().__init__(Cartao, db)
    
    def get_by_nome(self, nome: str) -> Optional[Cartao]:
        """Busca cartão por nome."""
        return self.db.query(self.model).filter(self.model.nome.ilike(f"%{nome}%")).first()
    
    def get_ativos(self) -> List[Cartao]:
        """Busca todos os cartões ativos."""
        return self.db.query(self.model).filter(self.model.ativo == True).all()

