"""Formatador de relatórios em texto."""
from decimal import Decimal
from datetime import datetime
from typing import List, Dict
from models.receita import Receita
from models.despesa import Despesa
from models.parcelamento import Parcelamento
from utils.formatters import format_currency, format_date


class TextReportFormatter:
    """Formatador de relatórios em texto para Telegram."""
    
    def format_monthly_report(
        self,
        total_receitas: Decimal,
        total_despesas: Decimal,
        saldo: Decimal,
        receitas: List[Receita],
        despesas: List[Despesa],
        gastos_por_categoria: Dict[str, Decimal],
        gastos_por_cartao: Dict[str, Decimal],
        parcelamentos_ativos: List[Parcelamento],
        mes: datetime
    ) -> str:
        """
        Formata relatório mensal em texto.
        
        Args:
            total_receitas: Total de receitas
            total_despesas: Total de despesas
            saldo: Saldo atual
            receitas: Lista de receitas
            despesas: Lista de despesas
            gastos_por_categoria: Dicionário categoria -> total
            gastos_por_cartao: Dicionário cartão -> total
            parcelamentos_ativos: Lista de parcelamentos ativos
            mes: Mês do relatório
        
        Returns:
            Texto formatado
        """
        mes_nome = mes.strftime("%B de %Y").title()
        
        report = f"📊 *RELATÓRIO FINANCEIRO - {mes_nome}*\n\n"
        
        # Resumo
        report += "💰 *RESUMO*\n"
        report += f"Receitas: {format_currency(total_receitas)}\n"
        report += f"Despesas: {format_currency(total_despesas)}\n"
        report += f"Saldo: {format_currency(saldo)}\n\n"
        
        # Gastos por categoria
        if gastos_por_categoria:
            report += "📂 *GASTOS POR CATEGORIA*\n"
            for categoria, total in sorted(gastos_por_categoria.items(), key=lambda x: x[1], reverse=True):
                report += f"• {categoria.title()}: {format_currency(total)}\n"
            report += "\n"
        
        # Gastos por cartão
        if gastos_por_cartao:
            report += "💳 *GASTOS POR CARTÃO*\n"
            for cartao, total in sorted(gastos_por_cartao.items(), key=lambda x: x[1], reverse=True):
                report += f"• {cartao}: {format_currency(total)}\n"
            report += "\n"
        
        # Parcelamentos ativos
        if parcelamentos_ativos:
            report += "📅 *PARCELAMENTOS ATIVOS*\n"
            for parcela in parcelamentos_ativos[:10]:  # Limita a 10
                status = "✅ Pago" if parcela.pago else "⏳ Pendente"
                report += f"• {parcela.despesa.descricao or 'Sem descrição'}: "
                report += f"{format_currency(parcela.valor_parcela)} "
                report += f"({parcela.numero_parcela}/{parcela.total_parcelas}) - {status}\n"
            report += "\n"
        
        return report
    
    def format_receitas_list(self, receitas: List[Receita]) -> str:
        """Formata lista de receitas."""
        if not receitas:
            return "📝 Nenhuma receita registrada."
        
        text = "💰 *RECEITAS*\n\n"
        for receita in receitas:
            text += f"• {format_currency(receita.valor)} - {receita.tipo}"
            if receita.descricao:
                text += f" ({receita.descricao})"
            text += f"\n   {format_date(receita.data)}\n\n"
        
        return text
    
    def format_despesas_list(self, despesas: List[Despesa]) -> str:
        """Formata lista de despesas."""
        if not despesas:
            return "📝 Nenhuma despesa registrada."
        
        text = "💸 *DESPESAS*\n\n"
        for despesa in despesas:
            text += f"• {format_currency(despesa.valor)} - {despesa.categoria.nome}"
            if despesa.descricao:
                text += f" ({despesa.descricao})"
            text += f"\n   {format_date(despesa.data)} - {despesa.forma_pagamento}\n\n"
        
        return text

