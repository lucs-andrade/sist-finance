# Changelog

Todas as mudanças notáveis neste projeto serão documentadas neste arquivo.

## [1.0.0] - 2024-01-XX

### Adicionado
- Sistema completo de controle financeiro via chatbot Telegram
- Processamento de linguagem natural para registro de receitas e despesas
- Suporte a compras parceladas
- Associação de gastos a cartões específicos
- Geração de relatórios mensais em texto
- Geração de relatórios em PDF
- Comandos do bot: /start, /help, /saldo, /receitas, /despesas, /relatorio, /categorias, /cartoes, /parcelas
- Sistema de categorias pré-definidas
- Gerenciamento de cartões de crédito/débito
- Atualização automática de saldo
- Suporte a múltiplas formas de pagamento (crédito, débito, PIX, dinheiro)

### Arquitetura
- Arquitetura em camadas (Layered Architecture)
- Separação de responsabilidades (Bot, NLP, Services, Repositories)
- Uso de SQLAlchemy ORM
- Banco de dados SQLite

### Tecnologias
- python-telegram-bot v20+
- spaCy para NLP
- SQLAlchemy para ORM
- reportlab para geração de PDFs
- loguru para logging

