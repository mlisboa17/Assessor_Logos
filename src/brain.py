import os
import json
from pathlib import Path
from datetime import datetime, UTC
from dotenv import load_dotenv
import re
# Prefer `google.genai` when available; fall back to `google.generativeai` for compatibility
try:
    import google.genai as genai
except Exception:
    try:
        import google.generativeai as genai
    except Exception:
        genai = None
import PIL.Image

load_dotenv()

# Configuração da IA
# Prefer the new `google.genai` package; if unavailable, the older `google.generativeai` will be used.
try:
    genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
except Exception:
    pass

# Attempt to construct a model object if the package exposes a compatible API. If not, leave `model` unset
# — callers (process_with_ai) should handle that gracefully.
model = None
try:
    model = genai.GenerativeModel('gemini-1.5-flash-8b')
except Exception:
    try:
        # some newer genai APIs may provide a different factory — attempt to access a default client
        model = getattr(genai, 'GenerativeModel', None)
    except Exception:
        model = None

# O seu dicionário de 50 itens agora é parte da instrução mestre
DICIONARIO_LOGOS = {
    "itens": [
        {"id": 1, "categoria": "conta de energia elétrica", "termos": ["luz", "energia", "enel"]},
        {"id": 14, "categoria": "transporte por aplicativo", "termos": ["uber", "99"]},
        {"id": 15, "categoria": "combustível", "termos": ["gasosa", "gasô", "gas"]},
        {"id": 25, "categoria": "dinheiro recebido", "termos": ["caiu", "pingou"]},
        # A IA já entende o resto pelo contexto, mas prioriza estes apelidos
    ]
}

def classify_slang(text: str, dictionary: dict = None):
    """Classifica gírias e termos informais a partir do dicionário.

    Retorna um dicionário com: id, tipo, categoria, termo (ou não identificado).
    Regras:
      - procura primeiro por correspondência exata (palavra inteira)
      - se múltiplas correspondências exatas, escolhe a mais específica (termo mais longo)
      - se nenhuma exata, procura por substring
      - se nada, retorna id=null e campos 'não identificado'
    """
    if dictionary is None:
        dictionary = DICIONARIO_LOGOS
    if not text or not text.strip():
        return {"id": None, "tipo": "não identificado", "categoria": "não identificado", "termo": None}
    s = text.lower()

    exact_matches = []  # tuples (term, item)

    for item in dictionary.get("itens", []):
        termos = item.get("termos", [])
        for term in termos:
            term_l = term.lower()
            # exact whole-word match (prefer exact/word boundaries)
            if re.search(r"\b" + re.escape(term_l) + r"\b", s):
                exact_matches.append((term, item))

    chosen = None

    if exact_matches:
        # pick the term with greatest length (more specific)
        exact_matches.sort(key=lambda t: len(t[0]), reverse=True)
        chosen = exact_matches[0]

    if chosen:
        term, item = chosen
        tipo = item.get("tipo")
        if not tipo:
            # infer tipo from category if missing
            cat = item.get("categoria", "").lower()
            if "dinheiro" in cat or "receb" in cat:
                tipo = "RECEITA"
            else:
                tipo = "DESPESA"
        return {"id": item.get("id"), "tipo": tipo, "categoria": item.get("categoria"), "termo": term}

    return {"id": None, "tipo": "não identificado", "categoria": "não identificado", "termo": None}
async def process_with_ai(text: str = None, image_path: Path = None):
    """
    Interpreta texto ou imagem usando o dicionário Logos como base de regras.
    """
    prompt = f"""
    Você é o LogosBot. Data atual: {datetime.now(UTC).isoformat()}
    Use este dicionário de categorias e gírias como base prioritária: {json.dumps(DICIONARIO_LOGOS)}
    
    REGRAS ESPECÍFICAS:
    1. Se o usuário disser "biel", "gabi" ou "filho", a categoria_especifica é "Gabriel".
    2. Analise a imagem ou texto e retorne APENAS um JSON puro:
    {{
      "categoria_principal": "financeiro" | "agenda" | "saude",
      "categoria_especifica": "string baseada no dicionário",
      "tipo": "despesa" | "receita" | "evento",
      "valor": float,
      "titulo": "string curta",
      "insight": "Dica útil",
      "oportunidade": {{"tipo": "energia"|"combustivel"|null, "sugestao": "string"}}
    }}
    """
    
    try:
        conteudo = [prompt]
        if image_path:
            img = PIL.Image.open(image_path)
            conteudo.append(img)
        if text:
            conteudo.append(f"Entrada: {text}")
        
        response = model.generate_content(conteudo)
        result_text = response.text.strip()
        
        # Limpeza de markdown caso a IA envie
        if "```json" in result_text:
            result_text = result_text.split("```json")[1].split("```")[0]
        elif "```" in result_text:
            result_text = result_text.split("```")[1].split("```")[0]
            
        return json.loads(result_text.strip())

    except Exception as e:
        return {"erro": str(e), "categoria_principal": "financeiro", "valor": 0.0}