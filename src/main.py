import os
import shutil
import tempfile
from pathlib import Path
from datetime import datetime, UTC
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from pydantic import BaseModel
from typing import Optional

# Importa a lógica do seu cérebro e banco de dados
from .brain import process_with_ai
try:
    from .database_sqlite import save_finance_record, save_agenda_record, init_database
    USE_SQLITE = True
except ImportError:
    from .database import save_to_json
    USE_SQLITE = False

app = FastAPI(title="LogosBot API - Inteligência Multimodal")

# Inicializa o banco ao subir o servidor
@app.on_event("startup")
def startup_event():
    if USE_SQLITE:
        init_database()
        print("✅ Banco de dados SQLite inicializado via API")

@app.post("/processar")
async def api_processar(
    texto: Optional[str] = Form(None), 
    imagem: Optional[UploadFile] = File(None)
):
    """
    Endpoint principal que recebe texto ou imagem (nota fiscal/recibo)
    e processa com a mesma lógica do Bot do Telegram.
    """
    if not texto and not imagem:
        raise HTTPException(status_code=400, detail="Envie ao menos um texto ou uma imagem.")

    img_path = None
    try:
        # 1. Tratamento de Imagem Temporária
        if imagem:
            suffix = Path(imagem.filename).suffix
            with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
                shutil.copyfileobj(imagem.file, tmp)
                img_path = Path(tmp.name)

        # 2. Processamento com a IA (Gemini Flash)
        res = await process_with_ai(text=texto, image_path=img_path)

        # 3. Lógica de Persistência (Espelhada do Telegram)
        categoria_principal = res.get('categoria_principal') or 'financeiro'
        
        if categoria_principal == 'financeiro':
            record = {
                "timestamp": datetime.now(UTC).isoformat(),
                "type": res.get('tipo', 'despesa'),
                "category": res.get('categoria_especifica', 'alimentacao'),
                "amount": res.get('valor', 0),
                "description": res.get('titulo', '')
            }
            if USE_SQLITE:
                save_finance_record(record)
            else:
                save_to_json(Path("data/finance.json"), record)

        elif categoria_principal == 'agenda':
            record = {
                "title": res.get('titulo', ''),
                "start": res.get('data_hora', datetime.now(UTC).isoformat())
            }
            if USE_SQLITE:
                save_agenda_record(record)
            else:
                save_to_json(Path("data/agenda.json"), record)

        # 4. Retorno estruturado para o Front-end/Dashboard
        return {
            "status": "success",
            "data": res,
            "metadata": {
                "processed_at": datetime.now(UTC).isoformat(),
                "database_used": "SQLite" if USE_SQLITE else "JSON"
            }
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro interno: {str(e)}")
    
    finally:
        # Limpeza de arquivo temporário
        if img_path and img_path.exists():
            os.remove(img_path)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)