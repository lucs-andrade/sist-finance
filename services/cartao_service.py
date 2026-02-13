"""Serviço de gerenciamento de cartões."""
from decimal import Decimal
from typing import List, Optional
from sqlalchemy.orm import Session
from models.cartao import Cartao
from repositories.cartao_repository import CartaoRepository


class CartaoService:
    """Serviço para gerenciamento de cartões."""
    
    def __init__(self, db: Session):
        self.db = db
        self.repository = CartaoRepository(db)
    
    def criar_cartao(
        self,
        nome: str,
        tipo: str,
        limite: Optional[Decimal] = None
    ) -> Cartao:
        """Cria um novo cartão."""
        if tipo not in ["credito", "debito"]:
            raise ValueError("Tipo de cartão deve ser 'credito' ou 'debito'")
        
        if tipo == "credito" and limite is None:
            raise ValueError("Cartão de crédito deve ter limite definido")
        
        cartao = Cartao(
            nome=nome,
            tipo=tipo,
            limite=limite,
            ativo=True
        )
        return self.repository.create(cartao)
    
    def listar_cartoes(self, apenas_ativos: bool = True) -> List[Cartao]:
        """Lista todos os cartões."""
        if apenas_ativos:
            return self.repository.get_ativos()
        return self.repository.get_all()
    
    def buscar_por_nome(self, nome: str) -> Optional[Cartao]:
        """Busca cartão por nome (busca parcial)."""
        return self.repository.get_by_nome(nome)
    
    def get_cartao(self, cartao_id: int) -> Optional[Cartao]:
        """Busca cartão por ID."""
        return self.repository.get(cartao_id)
    
    def atualizar_cartao(self, cartao: Cartao) -> Cartao:
        """Atualiza um cartão."""
        return self.repository.update(cartao)
    
    def desativar_cartao(self, cartao_id: int) -> bool:
        """Desativa um cartão."""
        cartao = self.repository.get(cartao_id)
        if cartao:
            cartao.ativo = False
            self.repository.update(cartao)
            return True
        return False

