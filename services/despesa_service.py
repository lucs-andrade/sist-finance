"""Serviço de gerenciamento de despesas."""
from decimal import Decimal
from datetime import datetime
from typing import List, Optional
from sqlalchemy.orm import Session
from models.despesa import Despesa
from models.parcelamento import Parcelamento
from repositories.despesa_repository import DespesaRepository
from repositories.parcelamento_repository import ParcelamentoRepository
from services.saldo_service import SaldoService
from services.categoria_service import CategoriaService
from services.cartao_service import CartaoService
from utils.validators import validate_currency, validate_date


class DespesaService:
    """Serviço para gerenciamento de despesas."""
    
    def __init__(self, db: Session):
        self.db = db
        self.repository = DespesaRepository(db)
        self.parcelamento_repository = ParcelamentoRepository(db)
        self.saldo_service = SaldoService(db)
        self.categoria_service = CategoriaService(db)
        self.cartao_service = CartaoService(db)
    
    def criar_despesa(
        self,
        valor: Decimal | float | str,
        categoria_id: int,
        forma_pagamento: str,
        descricao: Optional[str] = None,
        cartao_id: Optional[int] = None,
        data: Optional[datetime] = None,
        is_parcelada: bool = False,
        numero_parcelas: Optional[int] = None
    ) -> Despesa:
        """
        Cria uma nova despesa.
        
        Args:
            valor: Valor da despesa
            categoria_id: ID da categoria
            forma_pagamento: Forma de pagamento (credito, debito, pix, dinheiro)
            descricao: Descrição opcional
            cartao_id: ID do cartão (opcional)
            data: Data da despesa (padrão: hoje)
            is_parcelada: Se a compra é parcelada
            numero_parcelas: Número de parcelas (se parcelada)
        
        Returns:
            Despesa criada
        """
        valor_decimal = validate_currency(valor)
        
        if data is None:
            data = datetime.utcnow()
        else:
            data = validate_date(data)
        
        # Valida categoria
        categoria = self.categoria_service.get_categoria(categoria_id)
        if not categoria:
            raise ValueError(f"Categoria {categoria_id} não encontrada")
        
        # Valida cartão se fornecido
        if cartao_id:
            cartao = self.cartao_service.get_cartao(cartao_id)
            if not cartao:
                raise ValueError(f"Cartão {cartao_id} não encontrado")
            if not cartao.ativo:
                raise ValueError(f"Cartão {cartao_id} está inativo")
        
        despesa = Despesa(
            valor=valor_decimal,
            descricao=descricao,
            categoria_id=categoria_id,
            forma_pagamento=forma_pagamento,
            cartao_id=cartao_id,
            data=data,
            is_parcelada=is_parcelada
        )
        
        despesa = self.repository.create(despesa)
        
        # Cria parcelamentos se necessário
        if is_parcelada and numero_parcelas:
            self._criar_parcelamentos(despesa, numero_parcelas, data)
        
        # Atualiza saldo (apenas se não for crédito)
        self.saldo_service.subtrair_despesa(
            valor_decimal,
            despesa.id,
            forma_pagamento
        )
        
        return despesa
    
    def _criar_parcelamentos(
        self,
        despesa: Despesa,
        numero_parcelas: int,
        data_inicio: datetime
    ) -> List[Parcelamento]:
        """Cria os registros de parcelamento."""
        from dateutil.relativedelta import relativedelta
        
        valor_parcela = despesa.valor / numero_parcelas
        parcelamentos = []
        
        for i in range(1, numero_parcelas + 1):
            data_vencimento = data_inicio + relativedelta(months=i)
            parcela = Parcelamento(
                despesa_id=despesa.id,
                numero_parcela=i,
                total_parcelas=numero_parcelas,
                valor_parcela=valor_parcela,
                data_vencimento=data_vencimento,
                pago=False
            )
            parcela = self.parcelamento_repository.create(parcela)
            parcelamentos.append(parcela)
        
        return parcelamentos
    
    def listar_despesas(
        self,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
        skip: int = 0,
        limit: int = 100
    ) -> List[Despesa]:
        """Lista despesas no período."""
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
        """Calcula o total de despesas no período."""
        if start_date is None:
            start_date = datetime.utcnow().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        if end_date is None:
            end_date = datetime.utcnow()
        
        return self.repository.get_total_by_period(start_date, end_date)
    
    def get_despesa(self, despesa_id: int) -> Optional[Despesa]:
        """Busca despesa por ID."""
        return self.repository.get(despesa_id)

