"""Serviço de geração de relatórios."""
from decimal import Decimal
from datetime import datetime
from typing import Dict, List, Optional
from sqlalchemy.orm import Session
from collections import defaultdict
from services.receita_service import ReceitaService
from services.despesa_service import DespesaService
from services.saldo_service import SaldoService
from repositories.parcelamento_repository import ParcelamentoRepository


class ReportService:
    """Serviço para geração de relatórios financeiros."""
    
    def __init__(self, db: Session):
        self.db = db
        self.receita_service = ReceitaService(db)
        self.despesa_service = DespesaService(db)
        self.saldo_service = SaldoService(db)
        self.parcelamento_repository = ParcelamentoRepository(db)
    
    def gerar_relatorio_mensal(
        self,
        mes: Optional[int] = None,
        ano: Optional[int] = None
    ) -> Dict:
        """
        Gera relatório mensal completo.
        
        Args:
            mes: Mês (1-12), padrão: mês atual
            ano: Ano, padrão: ano atual
        
        Returns:
            Dicionário com dados do relatório
        """
        agora = datetime.utcnow()
        if mes is None:
            mes = agora.month
        if ano is None:
            ano = agora.year
        
        start_date = datetime(ano, mes, 1)
        if mes == 12:
            end_date = datetime(ano + 1, 1, 1)
        else:
            end_date = datetime(ano, mes + 1, 1)
        
        # Busca dados
        receitas = self.receita_service.listar_receitas(start_date, end_date)
        despesas = self.despesa_service.listar_despesas(start_date, end_date)
        
        total_receitas = Decimal(str(self.receita_service.get_total_periodo(start_date, end_date)))
        total_despesas = Decimal(str(self.despesa_service.get_total_periodo(start_date, end_date)))
        saldo = self.saldo_service.get_saldo_atual()
        
        # Gastos por categoria
        gastos_por_categoria = defaultdict(Decimal)
        for despesa in despesas:
            gastos_por_categoria[despesa.categoria.nome] += despesa.valor
        
        # Gastos por cartão
        gastos_por_cartao = defaultdict(Decimal)
        for despesa in despesas:
            if despesa.cartao:
                gastos_por_cartao[despesa.cartao.nome] += despesa.valor
        
        # Parcelamentos ativos
        parcelamentos_ativos = self.parcelamento_repository.get_ativos()
        
        return {
            "mes": start_date,
            "total_receitas": total_receitas,
            "total_despesas": total_despesas,
            "saldo": saldo,
            "receitas": receitas,
            "despesas": despesas,
            "gastos_por_categoria": dict(gastos_por_categoria),
            "gastos_por_cartao": dict(gastos_por_cartao),
            "parcelamentos_ativos": parcelamentos_ativos,
        }

