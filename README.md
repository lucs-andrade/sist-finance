# Sistema de Controle Financeiro via Chatbot Telegram

Sistema de controle financeiro pessoal baseado em chatbot no Telegram, desenvolvido em Python, com processamento de linguagem natural para registro de receitas e despesas.

## Funcionalidades

- ✅ Registro de receitas via chat em linguagem natural
- ✅ Registro de despesas via chat em linguagem natural
- ✅ Suporte a compras parceladas
- ✅ Associação de gastos a cartões específicos
- ✅ Armazenamento persistente dos dados
- ✅ Geração de relatório financeiro mensal
- ✅ Resumo mensal com totais, categorias e parcelamentos

## Requisitos

- Python 3.10+
- Token do bot Telegram (obtido via @BotFather)

## Instalação

Veja o arquivo [INSTALL.md](INSTALL.md) para instruções detalhadas de instalação.

**Resumo rápido:**
1. Crie ambiente virtual e instale dependências
2. Baixe modelo spaCy: `python -m spacy download pt_core_news_sm`
3. Configure `.env` com seu token do Telegram
4. Inicialize banco: `python scripts/init_db.py`
5. Execute: `python main.py`

## Comandos do Bot

- `/start` - Inicia o bot e mostra boas-vindas
- `/help` - Lista comandos e exemplos de uso
- `/saldo` - Mostra saldo atual
- `/receitas` - Lista receitas do mês
- `/despesas` - Lista despesas do mês
- `/relatorio` - Gera relatório mensal completo
- `/categorias` - Lista categorias disponíveis
- `/cartoes` - Lista cartões cadastrados
- `/parcelas` - Mostra parcelamentos ativos

## Exemplos de Uso

### Registrar Receita
```
Você: Recebi meu salário de 5000 reais
Bot: ✓ Receita registrada: R$ 5.000,00 (salário)
```

### Registrar Despesa
```
Você: Gastei 50 reais em comida hoje
Bot: ✓ Despesa registrada: R$ 50,00 em alimentação
```

### Compra Parcelada
```
Você: Comprei um notebook de 3000 reais no cartão nubank, 10x
Bot: ✓ Compra parcelada registrada: R$ 3.000,00 em 10x de R$ 300,00
```

## Estrutura do Projeto

```
Sist_Finance/
├── bot/              # Handlers e lógica do bot Telegram
├── nlp/              # Processamento de linguagem natural
├── services/         # Lógica de negócio
├── models/           # Modelos de dados (SQLAlchemy)
├── repositories/     # Acesso a dados
├── utils/            # Utilitários
├── reports/          # Geração de relatórios
├── config/           # Configurações
└── tests/            # Testes
```

## Tecnologias

- **python-telegram-bot**: Framework para bot Telegram
- **spaCy**: Processamento de linguagem natural
- **SQLAlchemy**: ORM para acesso a dados
- **SQLite**: Banco de dados
- **reportlab**: Geração de PDFs

## Licença

MIT

