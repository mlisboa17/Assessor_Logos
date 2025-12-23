# Assistente Logos

Projeto Assistente Logos — utilitários de finanças, agenda e integração com Telegram + IA.

## O que o CI faz
- Roda testes com `pytest` em Python 3.10, 3.11 e 3.12
- Executa `black --check` para verificação de formatação
- Executa `flake8` para lint

## Executando localmente
1. Instale dependências:

```bash
pip install -r requirements-dev.txt
pip install -r requirements.txt
```

2. Rodar testes:

```bash
python -m pytest -q
```

3. Rodar linters:

```bash
python -m black --check .
python -m flake8
```

## Observações
- O projeto suporta tanto `google-genai` (recomendado) quanto o pacote legado `google-generativeai`.
- Se quiser, posso abrir um PR contendo o workflow e as mudanças que fiz — diga se prefere que eu crie o PR agora.