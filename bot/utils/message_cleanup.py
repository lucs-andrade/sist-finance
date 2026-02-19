"""Agendamento de exclusão de mensagens para manter o chat limpo."""
import asyncio
from telegram.ext import ContextTypes


async def _delete_after_delay(
    context: ContextTypes.DEFAULT_TYPE,
    chat_id: int,
    user_message_id: int,
    bot_message_id: int,
    delay_seconds: int,
) -> None:
    """Aguarda o delay e apaga as mensagens. Ignora erros (ex.: já apagadas)."""
    await asyncio.sleep(delay_seconds)
    try:
        await context.bot.delete_message(chat_id=chat_id, message_id=user_message_id)
    except Exception:
        pass
    try:
        await context.bot.delete_message(chat_id=chat_id, message_id=bot_message_id)
    except Exception:
        pass


def schedule_delete_messages(
    context: ContextTypes.DEFAULT_TYPE,
    chat_id: int,
    user_message_id: int,
    bot_message_id: int,
    delay_seconds: int,
) -> None:
    """
    Agenda a exclusão da mensagem do usuário e da resposta do bot após delay_seconds.
    Não bloqueia o handler; executa em background.
    """
    asyncio.create_task(
        _delete_after_delay(context, chat_id, user_message_id, bot_message_id, delay_seconds)
    )
