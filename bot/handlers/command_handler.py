"""Handlers de comandos do bot."""
from telegram import Update
from telegram.ext import ContextTypes
from sqlalchemy.orm import Session
from config.database import get_db
from config.settings import settings
from bot.utils.message_cleanup import schedule_delete_messages
from services.receita_service import ReceitaService
from services.despesa_service import DespesaService
from services.saldo_service import SaldoService
from services.categoria_service import CategoriaService
from services.cartao_service import CartaoService
from services.report_service import ReportService
from repositories.parcelamento_repository import ParcelamentoRepository
from reports.text_formatter import TextReportFormatter
from utils.formatters import format_currency


async def _reply_and_maybe_schedule_delete(
    update: Update, context: ContextTypes.DEFAULT_TYPE, text: str, parse_mode: str = "Markdown"
) -> None:
    """Envia a resposta e, se configurado, agenda exclusão das mensagens."""
    sent = await update.message.reply_text(text, parse_mode=parse_mode)
    if settings.DELETE_MESSAGES_AFTER_SECONDS > 0:
        schedule_delete_messages(
            context,
            update.effective_chat.id,
            update.message.message_id,
            sent.message_id,
            settings.DELETE_MESSAGES_AFTER_SECONDS,
        )


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handler do comando /start."""
    welcome_message = """
👋 *Bem-vindo ao Sistema Financeiro!*

Eu sou seu assistente financeiro pessoal. Você pode me falar sobre suas receitas e despesas em linguagem natural.

*Exemplos:*
• "Recebi meu salário de 5000 reais"
• "Gastei 50 reais em comida hoje"
• "Comprei um notebook de 3000 reais no cartão nubank, 10x"

*Comandos disponíveis:*
/help - Ver ajuda completa
/saldo - Ver saldo atual
/receitas - Listar receitas do mês
/despesas - Listar despesas do mês
/relatorio - Gerar relatório mensal
/categorias - Ver categorias
/cartoes - Ver cartões
/parcelas - Ver parcelamentos ativos
"""
    await _reply_and_maybe_schedule_delete(update, context, welcome_message)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handler do comando /help."""
    help_message = """
📚 *AJUDA - Sistema Financeiro*

*Como usar:*
Você pode me falar sobre suas finanças em linguagem natural. Eu entendo frases como:

*Registrar Receita:*
• "Recebi meu salário de 5000 reais"
• "Ganhei 200 reais com freela"
• "Entrou 1000 reais na conta"

*Registrar Despesa:*
• "Gastei 50 reais em comida hoje"
• "Comprei um livro de 30 reais"
• "Paguei 200 reais de aluguel"

*Compras Parceladas:*
• "Comprei um notebook de 3000 reais no cartão nubank, 10x"
• "Paguei 500 reais no crédito, 5 parcelas"

*Consultas:*
• "Quanto tenho?"
• "Quanto gastei esse mês?"
• "Qual meu saldo?"

*Comandos:*
/start - Iniciar bot
/help - Esta ajuda
/saldo - Ver saldo atual
/receitas - Listar receitas do mês
/despesas - Listar despesas do mês
/relatorio - Relatório mensal completo
/categorias - Ver categorias disponíveis
/cartoes - Ver cartões cadastrados
/parcelas - Ver parcelamentos ativos
"""
    await _reply_and_maybe_schedule_delete(update, context, help_message)


async def saldo_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handler do comando /saldo."""
    db = next(get_db())
    try:
        saldo_service = SaldoService(db)
        saldo = saldo_service.get_saldo_atual()
        message = f"💰 *Seu saldo atual:* {format_currency(saldo)}"
        await _reply_and_maybe_schedule_delete(update, context, message)
    finally:
        db.close()


async def receitas_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handler do comando /receitas."""
    db = next(get_db())
    try:
        receita_service = ReceitaService(db)
        receitas = receita_service.listar_receitas()
        formatter = TextReportFormatter()
        message = formatter.format_receitas_list(receitas)
        await _reply_and_maybe_schedule_delete(update, context, message)
    finally:
        db.close()


async def despesas_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handler do comando /despesas."""
    db = next(get_db())
    try:
        despesa_service = DespesaService(db)
        despesas = despesa_service.listar_despesas()
        formatter = TextReportFormatter()
        message = formatter.format_despesas_list(despesas)
        await _reply_and_maybe_schedule_delete(update, context, message)
    finally:
        db.close()


async def relatorio_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handler do comando /relatorio."""
    db = next(get_db())
    try:
        report_service = ReportService(db)
        report_data = report_service.gerar_relatorio_mensal()
        formatter = TextReportFormatter()
        message = formatter.format_monthly_report(
            report_data["total_receitas"],
            report_data["total_despesas"],
            report_data["saldo"],
            report_data["receitas"],
            report_data["despesas"],
            report_data["gastos_por_categoria"],
            report_data["gastos_por_cartao"],
            report_data["parcelamentos_ativos"],
            report_data["mes"]
        )
        await _reply_and_maybe_schedule_delete(update, context, message)
    finally:
        db.close()


async def categorias_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handler do comando /categorias."""
    db = next(get_db())
    try:
        categoria_service = CategoriaService(db)
        categorias = categoria_service.listar_categorias()
        message = "📂 *CATEGORIAS DISPONÍVEIS*\n\n"
        for categoria in categorias:
            message += f"• {categoria.nome.title()}"
            if categoria.descricao:
                message += f" - {categoria.descricao}"
            message += "\n"
        await _reply_and_maybe_schedule_delete(update, context, message)
    finally:
        db.close()


async def cartoes_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handler do comando /cartoes."""
    db = next(get_db())
    try:
        cartao_service = CartaoService(db)
        cartoes = cartao_service.listar_cartoes()
        if not cartoes:
            message = "💳 Nenhum cartão cadastrado."
        else:
            message = "💳 *CARTÕES CADASTRADOS*\n\n"
            for cartao in cartoes:
                message += f"• {cartao.nome} ({cartao.tipo})"
                if cartao.limite:
                    message += f" - Limite: {format_currency(cartao.limite)}"
                message += "\n"
        await _reply_and_maybe_schedule_delete(update, context, message)
    finally:
        db.close()


async def parcelas_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handler do comando /parcelas."""
    db = next(get_db())
    try:
        parcelamento_repository = ParcelamentoRepository(db)
        parcelas = parcelamento_repository.get_ativos()
        if not parcelas:
            message = "📅 Nenhum parcelamento ativo."
        else:
            message = "📅 *PARCELAMENTOS ATIVOS*\n\n"
            for parcela in parcelas[:20]:  # Limita a 20
                status = "✅ Pago" if parcela.pago else "⏳ Pendente"
                message += f"• {parcela.despesa.descricao or 'Sem descrição'}: "
                message += f"{format_currency(parcela.valor_parcela)} "
                message += f"({parcela.numero_parcela}/{parcela.total_parcelas}) - {status}\n"
                message += f"  Vencimento: {parcela.data_vencimento.strftime('%d/%m/%Y')}\n\n"
        await _reply_and_maybe_schedule_delete(update, context, message)
    finally:
        db.close()

