# Como criar o arquivo .env

## Passo a passo:

1. **Na raiz do projeto**, crie um arquivo chamado `.env` (sem extensão)

2. **Cole o seguinte conteúdo** no arquivo:

```
GEMINI_API_KEY=sua_chave_aqui
TELEGRAM_TOKEN=seu_token_do_bot_aqui
```

3. **Substitua os valores** pelas suas chaves reais:

### Como obter a GEMINI_API_KEY:
- Acesse: https://makersuite.google.com/app/apikey
- Faça login com sua conta Google
- Clique em "Create API Key"
- Copie a chave gerada

### Como obter o TELEGRAM_TOKEN:
- Abra o Telegram e procure por **@BotFather**
- Envie o comando: `/newbot`
- Siga as instruções para criar seu bot
- Quando terminar, o BotFather enviará um token (algo como: `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`)
- Copie esse token

4. **Salve o arquivo** `.env` na raiz do projeto

## Exemplo de arquivo .env completo:

```
GEMINI_API_KEY=AIzaSyAbCdEfGhIjKlMnOpQrStUvWxYz1234567
TELEGRAM_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyz-1234567890
```

## ⚠️ IMPORTANTE:
- **NUNCA** compartilhe seu arquivo `.env`
- **NUNCA** faça commit do `.env` no Git
- O arquivo `.env` já está no `.gitignore` para sua proteção

