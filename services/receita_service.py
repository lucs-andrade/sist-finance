"""Serviço de gerenciamento de receitas."""
from decimal import Decimal
from datetime import datetime
from typing import List, Optional
from sqlalchemy.orm import Session
from models.receita import Receita
from repositories.receita_repository import ReceitaRepository
from services.saldo_service import SaldoService
from utils.validators import validate_currency, validate_date


class ReceitaService:
    """Serviço para gerenciamento de receitas."""
    
    def __init__(self, db: Session):
        self.db = db
        self.repository = ReceitaRepository(db)
        self.saldo_service = SaldoService(db)
    
    def criar_receita(
        self,
        valor: Decimal | float | str,
        tipo: str = "renda_pontual",
        descricao: Optional[str] = None,
        data: Optional[datetime] = None
    ) -> Receita:
        """
        Cria uma nova receita.
        
        Args:
            valor: Valor da receita
            tipo: Tipo de receita (salario, extra, renda_pontual)
            descricao: Descrição opcional
            data: Data da receita (padrão: hoje)
        
        Returns:
            Receita criada
        """
        valor_decimal = validate_currency(valor)
        
        if data is None:
            data = datetime.utcnow()
        else:
            data = validate_date(data)
        
        receita = Receita(
            valor=valor_decimal,
            descricao=descricao,
            data=data,
            tipo=tipo
        )
        
        receita = self.repository.create(receita)
        
        # Atualiza saldo
        self.saldo_service.adicionar_receita(valor_decimal, receita.id)
        
        return receita
    
    def listar_receitas(
        self,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
        skip: int = 0,
        limit: int = 100
    ) -> List[Receita]:
        """Lista receitas no período."""
        if start_date is None:
            start_date = datetime.utcnow().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        if end_date is None:
            end_date = datetime.utcnow()
        
        return self.repository.get_by_period(start_date, end_date, skip, limit)
    
    def get_total_periodo(
        self,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ) -> float:
        """Calcula o total de receitas no período."""
        if start_date is None:
            start_date = datetime.utcnow().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        if end_date is None:
            end_date = datetime.utcnow()
        
        return self.repository.get_total_by_period(start_date, end_date)
    
    def get_receita(self, receita_id: int) -> Optional[Receita]:
        """Busca receita por ID."""
        return self.repository.get(receita_id)

