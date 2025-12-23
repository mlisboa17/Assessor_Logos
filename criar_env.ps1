# Script para criar o arquivo .env
# Execute: .\criar_env.ps1

Write-Host "=== Criando arquivo .env ===" -ForegroundColor Green
Write-Host ""

# Verificar se .env já existe
if (Test-Path ".env") {
    Write-Host "⚠️  O arquivo .env já existe!" -ForegroundColor Yellow
    $resposta = Read-Host "Deseja sobrescrever? (s/N)"
    if ($resposta -ne "s" -and $resposta -ne "S") {
        Write-Host "Operação cancelada." -ForegroundColor Yellow
        exit
    }
}

# Criar conteúdo do arquivo
$conteudo = @"
# Arquivo de configuração - Preencha com suas chaves reais

# Chave da API do Google Gemini
# Obtenha em: https://makersuite.google.com/app/apikey
GEMINI_API_KEY=AIzaSyBZI7DNv-NF0ii4E3YJOVf-amLpFazIptc

# Token do Bot do Telegram
# Obtenha em: https://t.me/BotFather (envie /newbot)
TELEGRAM_TOKEN=7981134120:AAEitSGFYPikNaRpiYmwb5SkTKrwLGjpZbI
"@

# Salvar arquivo
$conteudo | Out-File -FilePath ".env" -Encoding utf8 -NoNewline

Write-Host "✅ Arquivo .env criado com sucesso!" -ForegroundColor Green
Write-Host ""
Write-Host "📝 Próximos passos:" -ForegroundColor Cyan
Write-Host "   1. Abra o arquivo .env no editor"
Write-Host "   2. Substitua 'sua_chave_aqui' pela sua GEMINI_API_KEY"
Write-Host "   3. Substitua 'seu_token_do_bot_aqui' pelo seu TELEGRAM_TOKEN"
Write-Host ""
Write-Host "💡 Veja o arquivo COMO_CRIAR_ENV.md para mais detalhes" -ForegroundColor Yellow

