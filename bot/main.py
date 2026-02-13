"""Ponto de entrada do bot Telegram."""
import asyncio
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters
from loguru import logger
from config.settings import settings
from config.database import engine
from models import Base
from bot.handlers.command_handler import (
    start_command,
    help_command,
    saldo_command,
    receitas_command,
    despesas_command,
    relatorio_command,
    categorias_command,
    cartoes_command,
    parcelas_command
)
from bot.handlers.message_handler import message_handler


def init_database():
    """Inicializa o banco de dados."""
    Base.metadata.create_all(bind=engine)
    logger.info("Banco de dados inicializado")


def main():
    """Função principal para iniciar o bot."""
    # Valida configurações
    try:
        settings.validate()
    except ValueError as e:
        logger.error(f"Erro de configuração: {e}")
        return
    
    # Inicializa banco de dados
    init_database()
    
    # Cria aplicação do bot
    application = Application.builder().token(settings.TELEGRAM_BOT_TOKEN).build()
    
    # Registra handlers de comandos
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("saldo", saldo_command))
    application.add_handler(CommandHandler("receitas", receitas_command))
    application.add_handler(CommandHandler("despesas", despesas_command))
    application.add_handler(CommandHandler("relatorio", relatorio_command))
    application.add_handler(CommandHandler("categorias", categorias_command))
    application.add_handler(CommandHandler("cartoes", cartoes_command))
    application.add_handler(CommandHandler("parcelas", parcelas_command))
    
    # Registra handler de mensagens
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler))
    
    # Inicia o bot
    logger.info("Bot iniciado e aguardando mensagens...")
    try:
        application.run_polling(allowed_updates=Update.ALL_TYPES)
    except Exception as e:
        if "Conflict" in str(e) or "terminated by other getUpdates" in str(e):
            logger.error("❌ Erro: Outra instância do bot já está rodando!")
            logger.error("   Feche todas as outras instâncias do bot antes de iniciar novamente.")
        else:
            logger.error(f"Erro ao iniciar bot: {e}")
        raise


if __name__ == "__main__":
    main()

