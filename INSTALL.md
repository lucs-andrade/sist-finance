# Guia de Instalação

## Pré-requisitos

- Python 3.10 ou superior
- Token do bot Telegram (obtido via @BotFather no Telegram)

## Passo a Passo

### 1. Clone o repositório (se aplicável)

```bash
cd Sist_Finance
```

### 2. Crie um ambiente virtual

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Baixe o modelo de língua portuguesa do spaCy

```bash
python -m spacy download pt_core_news_sm
```

**Nota:** Se o comando acima não funcionar, você pode baixar manualmente:
- Acesse: https://github.com/explosion/spacy-models/releases
- Baixe o modelo `pt_core_news_sm` compatível com sua versão do spaCy
- Instale com: `pip install <arquivo_baixado>.whl`

### 5. Configure as variáveis de ambiente

1. Copie o arquivo de exemplo:
```bash
cp env.example .env
```

2. Edite o arquivo `.env` e adicione seu token do Telegram (e opcionalmente outras variáveis):
```
TELEGRAM_BOT_TOKEN=seu_token_aqui
# Opcional: apagar mensagens após N segundos para manter o chat limpo ao reabrir o Telegram (0 = desativado).
# DELETE_MESSAGES_AFTER_SECONDS=60
```

**Como obter o token:**
1. Abra o Telegram e procure por @BotFather
2. Envie `/newbot` e siga as instruções
3. Copie o token fornecido
4. Cole no arquivo `.env`

### 6. Inicialize o banco de dados

```bash
python -m scripts.init_db
```

Isso criará as tabelas e inicializará as categorias padrão.

### 7. Execute o bot

```bash
python main.py
```

O bot estará rodando e aguardando mensagens no Telegram!

## Verificação

1. Abra o Telegram
2. Procure pelo seu bot (nome que você escolheu no BotFather)
3. Envie `/start`
4. Você deve receber uma mensagem de boas-vindas

## Solução de Problemas

### Erro: "TELEGRAM_BOT_TOKEN não configurado"
- Verifique se o arquivo `.env` existe
- Verifique se o token está correto no arquivo `.env`

### Erro: "ModuleNotFoundError: No module named 'spacy'"
- Execute: `pip install -r requirements.txt`
- Verifique se o ambiente virtual está ativado

### Erro: "Can't find model 'pt_core_news_sm'"
- Execute: `python -m spacy download pt_core_news_sm`
- Se não funcionar, baixe manualmente do GitHub do spaCy

### Erro ao conectar ao banco de dados
- Verifique se tem permissões de escrita no diretório
- O arquivo `finance.db` será criado automaticamente

## Próximos Passos

Após a instalação, você pode:
- Enviar mensagens em linguagem natural para registrar receitas e despesas
- Usar comandos como `/saldo`, `/receitas`, `/despesas`
- Gerar relatórios mensais com `/relatorio`

Veja o README.md para mais exemplos de uso.

## Chat limpo e menu de comandosSe quiser que, ao reabrir o Telegram, o histórico de mensagens não apareça e só fique visível o menu de comandos (ícone `/` ao lado do campo de digitação):1. No `.env`, defina `DELETE_MESSAGES_AFTER_SECONDS` com o número de segundos após os quais as mensagens devem ser apagadas (ex.: `60` para 1 minuto). Use `0` ou omita para manter o comportamento padrão (mensagens permanecem).
2. O bot já registra o menu de comandos no Telegram; ao abrir o chat, a lista de comandos aparece no ícone `/`.
