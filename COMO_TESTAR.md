# 🧪 Como Testar o Bot

## Passo 1: Verificar Configuração

Execute o script de verificação:

```powershell
python testar_bot.py
```

Este script verifica:
- ✅ Se o arquivo `.env` existe e está configurado
- ✅ Se todas as dependências estão instaladas
- ✅ Se a estrutura de arquivos está correta

## Passo 2: Instalar Dependências (se necessário)

Se alguma dependência estiver faltando, instale (prefer the newer `google-genai`):

```powershell
pip install python-telegram-bot google-genai python-dotenv Pillow
# ou, para compatibilidade com a versão antiga:
# pip install google-generativeai
```

Ou atualize o `requirements.txt` e instale tudo:

```powershell
pip install -r requirements.txt
```

## Passo 3: Configurar o arquivo .env

Se ainda não criou o arquivo `.env`:

```powershell
.\criar_env.ps1
```

Depois edite o arquivo `.env` e preencha com suas chaves reais:
- `GEMINI_API_KEY` - Obtenha em: https://makersuite.google.com/app/apikey
- `TELEGRAM_TOKEN` - Obtenha com @BotFather no Telegram

Nota: este projeto suporta tanto o pacote novo (`google-genai` / módulo `google.genai`) quanto o pacote legado (`google-generativeai`), mas recomenda-se usar `google-genai`.

## Passo 4: Executar o Bot

### Opção 1: Executar como módulo
```powershell
python -m src.main
```

### Opção 2: Executar diretamente
```powershell
python src/main.py
```

Você deve ver a mensagem:
```
🚀 Bot rodando...
```

## Passo 5: Testar no Telegram

### Teste 1: Mensagem de Texto Financeira
Envie para o bot:
```
café 5 reais
```

**Resultado esperado:**
- ✅ Bot responde com título, valor e insight
- ✅ Dados salvos em `data/finance.json`

### Teste 2: Mensagem de Agenda
Envie para o bot:
```
consulta médica amanhã às 14h
```

**Resultado esperado:**
- ✅ Bot responde com evento agendado
- ✅ Dados salvos em `data/agenda.json`

### Teste 3: Foto de Recibo
Envie uma foto de um recibo ou conta

**Resultado esperado:**
- ✅ Bot processa a imagem
- ✅ Extrai informações financeiras
- ✅ Pode sugerir oportunidades (energia, combustível, etc.)
- ✅ Dados salvos em `data/finance.json`

### Teste 4: Oportunidades (Botões)
Envie algo relacionado a:
- **Energia**: "conta de luz 200 reais"
- **Combustível**: "gasolina 50 reais"

**Resultado esperado:**
- ✅ Bot identifica a oportunidade
- ✅ Mostra botão inline para ação
- ✅ Link para parceiro (se configurado)

## Passo 6: Verificar Dados Salvos

Verifique se os dados estão sendo salvos:

```powershell
# Ver dados financeiros
Get-Content data/finance.json | ConvertFrom-Json | Format-Table

# Ver agenda
Get-Content data/agenda.json | ConvertFrom-Json | Format-Table
```

Ou abra os arquivos JSON manualmente:
- `data/finance.json`
- `data/agenda.json`

## Troubleshooting

### Erro: "TELEGRAM_TOKEN não encontrado"
- Verifique se o arquivo `.env` existe na raiz do projeto
- Verifique se as variáveis estão escritas corretamente (sem espaços)

### Erro: "ModuleNotFoundError"
- Instale as dependências: `pip install python-telegram-bot google-generativeai python-dotenv Pillow`

### Erro: "GEMINI_API_KEY inválida"
- Verifique se a chave está correta no `.env`
- Teste a chave em: https://makersuite.google.com/app/apikey

### Bot não responde
- Verifique se o bot está rodando (deve mostrar "🚀 Bot rodando...")
- Verifique se você está enviando mensagens para o bot correto no Telegram
- Verifique os logs no terminal para erros

### Erro ao processar imagem
- Verifique se o Pillow está instalado: `pip install Pillow`
- Verifique se a imagem é válida

## Testes Avançados

### Teste de Performance
Envie múltiplas mensagens rapidamente para ver como o bot responde.

### Teste de Erros
Envie mensagens inválidas ou vazias para ver o tratamento de erros.

### Teste de Múltiplos Usuários
Peça para outras pessoas testarem o bot simultaneamente.

## Próximos Passos

Após testar com sucesso:
1. ✅ Configure os links reais dos parceiros nos botões
2. ✅ Ajuste os prompts da IA em `src/brain.py` se necessário
3. ✅ Configure deploy em produção (se necessário)

