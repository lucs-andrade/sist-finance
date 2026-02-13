"""Middleware de logging."""
from telegram import Update
from telegram.ext import ContextTypes
from loguru import logger


async def logging_middleware(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Middleware para logging de mensagens."""
    if update.message:
        user = update.message.from_user
        logger.info(
            f"Mensagem recebida de {user.first_name} (@{user.username}): {update.message.text}"
        )

