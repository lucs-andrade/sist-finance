"""Configurações centralizadas do sistema."""
import os
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv

# Carrega variáveis de ambiente
load_dotenv()

# Diretório base do projeto
BASE_DIR = Path(__file__).parent.parent


class Settings:
    """Configurações do sistema."""
    
    # Telegram
    TELEGRAM_BOT_TOKEN: str = os.getenv("TELEGRAM_BOT_TOKEN", "")
    # Se > 0, mensagens do usuário e do bot são apagadas após N segundos (chat limpo ao reabrir).
    DELETE_MESSAGES_AFTER_SECONDS: int = int(os.getenv("DELETE_MESSAGES_AFTER_SECONDS", "0"))
    
    # Database
    DATABASE_URL: str = os.getenv("DATABASE_URL", f"sqlite:///{BASE_DIR}/finance.db")
    
    # Timezone
    TIMEZONE: str = os.getenv("TIMEZONE", "America/Sao_Paulo")
    
    # Logging
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: Optional[str] = os.getenv("LOG_FILE", None)
    
    @classmethod
    def validate(cls) -> None:
        """Valida se as configurações obrigatórias estão presentes."""
        if not cls.TELEGRAM_BOT_TOKEN:
            raise ValueError("TELEGRAM_BOT_TOKEN não configurado no arquivo .env")


# Instância global de configurações
settings = Settings()

