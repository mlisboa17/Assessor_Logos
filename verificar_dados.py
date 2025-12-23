"""Script para verificar o que foi salvo nos arquivos JSON."""
import json
from pathlib import Path

def verificar_arquivo(caminho: Path, nome: str):
    """Verifica e exibe o conteúdo de um arquivo JSON."""
    print(f"\n{'='*60}")
    print(f"📁 {nome}: {caminho}")
    print('='*60)
    
    if not caminho.exists():
        print(f"❌ Arquivo não existe ainda (não foi salvo nada)")
        return
    
    try:
        with open(caminho, 'r', encoding='utf-8') as f:
            dados = json.load(f)
        
        if not dados:
            print("📭 Arquivo vazio (nenhum registro salvo)")
            return
        
        print(f"✅ Total de registros: {len(dados)}\n")
        
        for i, registro in enumerate(dados, 1):
            print(f"--- Registro {i} ---")
            for chave, valor in registro.items():
                print(f"  {chave}: {valor}")
            print()
            
    except json.JSONDecodeError:
        print("❌ Erro: Arquivo JSON inválido")
    except Exception as e:
        print(f"❌ Erro ao ler arquivo: {e}")

def main():
    print("🔍 VERIFICANDO DADOS SALVOS")
    print("="*60)
    
    # Verificar financeiro
    finance_path = Path("data/finance.json")
    verificar_arquivo(finance_path, "FINANCEIRO")
    
    # Verificar agenda
    agenda_path = Path("data/agenda.json")
    verificar_arquivo(agenda_path, "AGENDA")
    
    print("\n" + "="*60)
    print("💡 DICA: 'café' deveria ser salvo em FINANCEIRO, não em AGENDA")
    print("="*60)

if __name__ == "__main__":
    main()

