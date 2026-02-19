"""Handler principal de mensagens."""
from telegram import Update
from telegram.ext import ContextTypes
from sqlalchemy.orm import Session
from loguru import logger
from config.database import get_db
from config.settings import settings
from bot.utils.message_cleanup import schedule_delete_messages
from nlp.processor import NLPProcessor
from services.receita_service import ReceitaService
from services.despesa_service import DespesaService
from services.saldo_service import SaldoService
from services.categoria_service import CategoriaService
from services.cartao_service import CartaoService
from services.report_service import ReportService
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


async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handler principal para processar mensagens em linguagem natural."""
    if not update.message or not update.message.text:
        return
    
    text = update.message.text.strip()
    
    # Ignora comandos (começam com /)
    if text.startswith("/"):
        return
    
    db = next(get_db())
    try:
        # Processa com NLP
        nlp_processor = NLPProcessor()
        result = nlp_processor.process(text)
        
        intent = result["intent"]
        entities = result["entities"]
        
        response = await process_intent(intent, entities, db)
        
        if response:
            await _reply_and_maybe_schedule_delete(update, context, response)
        else:
            await _reply_and_maybe_schedule_delete(
                update, context, "❓ Não entendi. Tente usar um comando como /help para ver exemplos."
            )
    except Exception as e:
        logger.error(f"Erro ao processar mensagem: {e}")
        await _reply_and_maybe_schedule_delete(
            update, context, "❌ Ocorreu um erro ao processar sua mensagem. Tente novamente."
        )
    finally:
        db.close()


async def process_intent(intent: str, entities: dict, db: Session) -> str | None:
    """
    Processa a intenção e retorna resposta.
    
    Args:
        intent: Intenção detectada
        entities: Entidades extraídas
        db: Sessão do banco de dados
    
    Returns:
        Mensagem de resposta ou None
    """
    if intent == "REGISTRAR_RECEITA":
        return await process_registrar_receita(entities, db)
    
    elif intent == "REGISTRAR_DESPESA":
        return await process_registrar_despesa(entities, db)
    
    elif intent == "CONSULTAR_SALDO":
        saldo_service = SaldoService(db)
        saldo = saldo_service.get_saldo_atual()
        return f"💰 *Seu saldo atual:* {format_currency(saldo)}"
    
    elif intent == "CONSULTAR_GASTOS":
        despesa_service = DespesaService(db)
        total = despesa_service.get_total_periodo()
        return f"💸 *Total gasto este mês:* {format_currency(total)}"
    
    elif intent == "CONSULTAR_RECEITAS":
        receita_service = ReceitaService(db)
        total = receita_service.get_total_periodo()
        return f"💰 *Total recebido este mês:* {format_currency(total)}"
    
    elif intent == "GERAR_RELATORIO":
        report_service = ReportService(db)
        report_data = report_service.gerar_relatorio_mensal()
        formatter = TextReportFormatter()
        return formatter.format_monthly_report(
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
    
    return None


async def process_registrar_receita(entities: dict, db: Session) -> str:
    """Processa registro de receita."""
    if not entities.get("valor"):
        return "❌ Não consegui identificar o valor da receita. Exemplo: 'Recebi 5000 reais'"
    
    receita_service = ReceitaService(db)
    
    # Determina tipo de receita
    tipo = "renda_pontual"
    if any(word in entities.get("descricao", "").lower() for word in ["salário", "salario"]):
        tipo = "salario"
    elif any(word in entities.get("descricao", "").lower() for word in ["extra", "freela", "freelance"]):
        tipo = "extra"
    
    receita = receita_service.criar_receita(
        valor=entities["valor"],
        tipo=tipo,
        descricao=entities.get("descricao"),
        data=entities.get("data")
    )
    
    return f"✅ *Receita registrada:* {format_currency(receita.valor)} ({receita.tipo})"


async def process_registrar_despesa(entities: dict, db: Session) -> str:
    """Processa registro de despesa."""
    if not entities.get("valor"):
        return "❌ Não consegui identificar o valor da despesa. Exemplo: 'Gastei 50 reais em comida'"
    
    despesa_service = DespesaService(db)
    categoria_service = CategoriaService(db)
    cartao_service = CartaoService(db)
    
    # Busca categoria
    categoria_id = None
    if entities.get("categoria"):
        categoria = categoria_service.get_categoria_por_nome(entities["categoria"])
        if categoria:
            categoria_id = categoria.id
        else:
            # Usa categoria "outros" como padrão
            categoria = categoria_service.get_categoria_por_nome("outros")
            categoria_id = categoria.id if categoria else None
    else:
        # Tenta inferir da descrição
        categoria = categoria_service.get_categoria_por_nome("outros")
        categoria_id = categoria.id if categoria else None
    
    if not categoria_id:
        return "❌ Erro: Categoria não encontrada. Use /categorias para ver categorias disponíveis."
    
    # Busca cartão se mencionado
    cartao_id = None
    if entities.get("cartao"):
        cartao = cartao_service.buscar_por_nome(entities["cartao"])
        if cartao:
            cartao_id = cartao.id
    
    # Determina forma de pagamento
    forma_pagamento = entities.get("forma_pagamento") or "dinheiro"
    
    # Verifica se é parcelada
    is_parcelada = entities.get("parcelas") is not None
    numero_parcelas = entities.get("parcelas")
    
    # Se mencionou cartão mas não forma de pagamento, assume crédito
    if cartao_id and not entities.get("forma_pagamento"):
        cartao = cartao_service.get_cartao(cartao_id)
        if cartao and cartao.tipo == "credito":
            forma_pagamento = "credito"
    
    try:
        despesa = despesa_service.criar_despesa(
            valor=entities["valor"],
            categoria_id=categoria_id,
            forma_pagamento=forma_pagamento,
            descricao=entities.get("descricao"),
            cartao_id=cartao_id,
            data=entities.get("data"),
            is_parcelada=is_parcelada,
            numero_parcelas=numero_parcelas
        )
        
        response = f"✅ *Despesa registrada:* {format_currency(despesa.valor)}"
        if despesa.categoria:
            response += f" em {despesa.categoria.nome}"
        if is_parcelada and numero_parcelas:
            valor_parcela = despesa.valor / numero_parcelas
            response += f"\n📅 Parcelado em {numero_parcelas}x de {format_currency(valor_parcela)}"
        
        return response
    except ValueError as e:
        return f"❌ Erro: {str(e)}"

