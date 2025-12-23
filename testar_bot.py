"""Script para testar se o bot está configurado corretamente."""
import os
import sys
from pathlib import Path
from dotenv import load_dotenv

def verificar_env():
    """Verifica se o arquivo .env existe e tem as variáveis necessárias."""
    print("🔍 Verificando arquivo .env...")
    env_path = Path(".env")
    
    if not env_path.exists():
        print("❌ Arquivo .env não encontrado!")
        print("💡 Execute: .\\criar_env.ps1 ou crie manualmente")
        return False
    
    load_dotenv()
    token = os.environ.get("TELEGRAM_TOKEN")
    gemini_key = os.environ.get("GEMINI_API_KEY")
    
    if not token or token == "seu_token_do_bot_aqui":
        print("❌ TELEGRAM_TOKEN não configurado no .env")
        return False
    
    if not gemini_key or gemini_key == "sua_chave_aqui":
        print("❌ GEMINI_API_KEY não configurado no .env")
        return False
    
    print("✅ Arquivo .env configurado corretamente")
    return True

def verificar_dependencias():
    """Verifica se as dependências estão instaladas."""
    print("\n🔍 Verificando dependências...")
    dependencias = {
        "python-telegram-bot": "telegram",
        # support either new module name or legacy one
        "google-genai (google.genai)": "google.genai",
        "google-generativeai (deprecated)": "google.generativeai",
        "python-dotenv": "dotenv",
        "Pillow": "PIL"
    }
    
    faltando = []
    for pacote, modulo in dependencias.items():
        try:
            __import__(modulo)
            print(f"✅ {pacote} instalado")
        except ImportError:
            print(f"❌ {pacote} NÃO instalado")
            faltando.append(pacote)
    
    if faltando:
        print(f"\n⚠️  Instale as dependências faltantes:")
        print(f"pip install {' '.join(faltando)}")
        return False
    
    return True

def verificar_estrutura():
    """Verifica se a estrutura de arquivos está correta."""
    print("\n🔍 Verificando estrutura de arquivos...")
    arquivos_necessarios = [
        "src/main.py",
        "src/brain.py",
        "src/database.py"
    ]
    
    todos_ok = True
    for arquivo in arquivos_necessarios:
        if Path(arquivo).exists():
            print(f"✅ {arquivo} existe")
        else:
            print(f"❌ {arquivo} NÃO encontrado")
            todos_ok = False
    
    return todos_ok

def main():
    print("=" * 50)
    print("🧪 TESTE DE CONFIGURAÇÃO DO BOT")
    print("=" * 50)
    
    tudo_ok = True
    tudo_ok &= verificar_env()
    tudo_ok &= verificar_dependencias()
    tudo_ok &= verificar_estrutura()
    
    print("\n" + "=" * 50)
    if tudo_ok:
        print("✅ TUDO PRONTO! Você pode executar o bot:")
        print("   python -m src.main")
        print("\n💡 Ou execute diretamente:")
        print("   python src/main.py")
    else:
        print("❌ Ainda há problemas a resolver antes de executar")
        sys.exit(1)
    print("=" * 50)

if __name__ == "__main__":
    main()

