# 📝 Como o Bot Salva os Dados

## Processo de Salvamento

Quando você envia uma mensagem para o bot, ele:

1. **Processa com IA** (`src/brain.py`)
   - A IA analisa sua mensagem
   - Classifica em: `financeiro`, `agenda` ou `saude`
   - Extrai informações (valor, título, data, etc.)

2. **Salva no arquivo correto** (`src/main.py` + `src/database.py`)

## Exemplo: Quando você digita "café 5 reais"

### O que a IA retorna:
```json
{
  "categoria": "financeiro",
  "tipo": "despesa",
  "valor": 5.0,
  "titulo": "Café",
  "data_hora": "2025-12-22T02:15:30.123456+00:00",
  "insight": "Pequeno gasto do dia!",
  "oportunidade": {
    "tipo": null,
    "sugestao": "",
    "link": ""
  }
}
```

### O que é salvo em `data/finance.json`:
```json
[
  {
    "id": 1737512130,
    "timestamp": "2025-12-22T02:15:30.123456+00:00",
    "type": "despesa",
    "amount": "5.0",
    "description": "Café"
  }
]
```

## Estrutura dos Arquivos

### `data/finance.json` (Gastos e Receitas)
```json
[
  {
    "id": 1737512130,
    "timestamp": "2025-12-22T02:15:30+00:00",
    "type": "despesa",
    "amount": "5.0",
    "description": "Café"
  },
  {
    "id": 1737512200,
    "timestamp": "2025-12-22T02:16:40+00:00",
    "type": "despesa",
    "amount": "30.0",
    "description": "Almoço"
  }
]
```

### `data/agenda.json` (Eventos e Compromissos)
```json
[
  {
    "id": 1737512300,
    "title": "Consulta Médica",
    "start": "2025-12-23T14:00:00+00:00"
  },
  {
    "id": 1737512400,
    "title": "Reunião de Trabalho",
    "start": "2025-12-22T10:00:00+00:00"
  }
]
```

## Como Verificar o que Foi Salvo

### Opção 1: Script Python
```powershell
python verificar_dados.py
```

### Opção 2: PowerShell
```powershell
# Ver financeiro
Get-Content data\finance.json | ConvertFrom-Json | Format-Table

# Ver agenda
Get-Content data\agenda.json | ConvertFrom-Json | Format-Table
```

### Opção 3: Abrir Manualmente
Abra os arquivos:
- `data/finance.json`
- `data/agenda.json`

## ⚠️ Importante

- A pasta `data/` é criada **automaticamente** quando o bot salva o primeiro registro
- Se você digitou "café" e foi salvo na **agenda**, significa que a IA classificou errado
- Para garantir que "café" seja financeiro, digite: **"café 5 reais"** (com valor)

## Código que Faz o Salvamento

**Em `src/main.py` (linhas 37-51):**
```python
# Salva no banco de dados conforme a categoria
if res.get('categoria') == 'financeiro':
    save_to_json(DB_FINANCE, {
        "id": int(datetime.now(UTC).timestamp()),
        "timestamp": datetime.now(UTC).isoformat(),
        "type": res.get('tipo', 'despesa'),
        "amount": str(res.get('valor', 0)),
        "description": res.get('titulo', '')
    })
elif res.get('categoria') == 'agenda':
    save_to_json(DB_AGENDA, {
        "id": int(datetime.now(UTC).timestamp()),
        "title": res.get('titulo', ''),
        "start": res.get('data_hora', datetime.now(UTC).isoformat())
    })
```

**Em `src/database.py` (função `save_to_json`):**
- Cria a pasta `data/` se não existir
- Lê o arquivo JSON existente (ou cria lista vazia)
- Adiciona o novo registro
- Salva tudo de volta no arquivo

