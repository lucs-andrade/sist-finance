"""Gerador de PDFs para relatórios."""
from decimal import Decimal
from datetime import datetime
from typing import List, Dict
from io import BytesIO
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from models.receita import Receita
from models.despesa import Despesa
from models.parcelamento import Parcelamento
from utils.formatters import format_currency, format_date


class PDFReportGenerator:
    """Gerador de relatórios em PDF."""
    
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _setup_custom_styles(self):
        """Configura estilos customizados."""
        self.title_style = ParagraphStyle(
            'CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#2c3e50'),
            spaceAfter=30,
            alignment=1  # Center
        )
        
        self.heading_style = ParagraphStyle(
            'CustomHeading',
            parent=self.styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#34495e'),
            spaceAfter=12,
            spaceBefore=20
        )
    
    def generate_monthly_report(
        self,
        output_path: str,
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
        Gera relatório mensal em PDF.
        
        Args:
            output_path: Caminho para salvar o PDF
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
            Caminho do arquivo gerado
        """
        doc = SimpleDocTemplate(output_path, pagesize=A4)
        story = []
        
        # Título
        mes_nome = mes.strftime("%B de %Y").title()
        title = Paragraph(f"Relatório Financeiro - {mes_nome}", self.title_style)
        story.append(title)
        story.append(Spacer(1, 0.3 * inch))
        
        # Resumo
        story.append(Paragraph("Resumo", self.heading_style))
        resumo_data = [
            ["Receitas", format_currency(total_receitas)],
            ["Despesas", format_currency(total_despesas)],
            ["Saldo", format_currency(saldo)],
        ]
        resumo_table = Table(resumo_data, colWidths=[3 * inch, 2 * inch])
        resumo_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 12),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ]))
        story.append(resumo_table)
        story.append(Spacer(1, 0.2 * inch))
        
        # Gastos por categoria
        if gastos_por_categoria:
            story.append(Paragraph("Gastos por Categoria", self.heading_style))
            categoria_data = [["Categoria", "Total"]]
            for categoria, total in sorted(gastos_por_categoria.items(), key=lambda x: x[1], reverse=True):
                categoria_data.append([categoria.title(), format_currency(total)])
            
            categoria_table = Table(categoria_data, colWidths=[3 * inch, 2 * inch])
            categoria_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
                ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ]))
            story.append(categoria_table)
            story.append(Spacer(1, 0.2 * inch))
        
        # Gastos por cartão
        if gastos_por_cartao:
            story.append(Paragraph("Gastos por Cartão", self.heading_style))
            cartao_data = [["Cartão", "Total"]]
            for cartao, total in sorted(gastos_por_cartao.items(), key=lambda x: x[1], reverse=True):
                cartao_data.append([cartao, format_currency(total)])
            
            cartao_table = Table(cartao_data, colWidths=[3 * inch, 2 * inch])
            cartao_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
                ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ]))
            story.append(cartao_table)
            story.append(Spacer(1, 0.2 * inch))
        
        # Parcelamentos ativos
        if parcelamentos_ativos:
            story.append(Paragraph("Parcelamentos Ativos", self.heading_style))
            parcela_data = [["Descrição", "Valor", "Parcela", "Status"]]
            for parcela in parcelamentos_ativos[:20]:  # Limita a 20
                status = "Pago" if parcela.pago else "Pendente"
                parcela_data.append([
                    parcela.despesa.descricao or "Sem descrição",
                    format_currency(parcela.valor_parcela),
                    f"{parcela.numero_parcela}/{parcela.total_parcelas}",
                    status
                ])
            
            parcela_table = Table(parcela_data, colWidths=[2.5 * inch, 1.5 * inch, 1 * inch, 1 * inch])
            parcela_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, -1), 9),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
                ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ]))
            story.append(parcela_table)
        
        # Gera PDF
        doc.build(story)
        return output_path

