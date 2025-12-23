import importlib.util
import pathlib
from decimal import Decimal
import pytest

spec = importlib.util.spec_from_file_location(
    "app", pathlib.Path(__file__).resolve().parents[1] / "app.py"
)
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)

parse_finance_text = app.parse_finance_text


def test_parse_almoço():
    info = parse_finance_text("almoço 10 reais")
    assert info["type"] == "expense"
    assert info["category"] == "food"
    assert info["amount"] == Decimal("10")


def test_parse_salario():
    info = parse_finance_text("salario 10.000,00")
    assert info["type"] == "income"
    assert info["category"] == "salary"
    assert info["amount"] == Decimal("10000.00")


def test_parse_missing_amount():
    with pytest.raises(ValueError):
        parse_finance_text("almoço coisa")


def test_parse_gastei_expense():
    info = parse_finance_text("gastei 10 reais")
    assert info["type"] == "expense"
    assert info["category"] == "other"
    assert info["amount"] == Decimal("10")


def test_parse_recebi_income():
    info = parse_finance_text("recebi 1.500,00")
    assert info["type"] == "income"
    assert info["category"] == "other"
    assert info["amount"] == Decimal("1500.00")


def test_parse_almocei_verb_food():
    info = parse_finance_text("almocei 15")
    assert info["type"] == "expense"
    assert info["category"] == "food"
    assert info["amount"] == Decimal("15")


# Adicione este bloco no final de tests/test_finance.py

def test_ai_finance_photo():
    """Testa se a IA consegue processar uma imagem (recibo) e retornar o JSON correto."""
    # usa o módulo `app` já carregado no topo do arquivo
    process_with_ai = app.process_with_ai
    import tempfile
    import os
    from pathlib import Path

    # Cria um arquivo temporário de imagem (simulando um recibo)
    with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as tmp:
        # Nota: Não precisamos de uma imagem real, apenas de um arquivo válido para a IA processar
        # Aqui, estamos criando um arquivo JPEG vazio válido
        tmp.write(b'\xff\xd8\xff\xe0\x00\x10JFIF\x00\x01\x01\x01\x00\x48\x00\x48\x00\x00\xff\xdb\x00C\x00\x03\x02\x02\x02\x02\x02\x03\x02\x02\x02\x03\x05\x03\x03\x03\x03\x05\x08\x05\x05\x04\x04\x08\x0a\x07\x07\x08\x05\x07\x07\x09\x0b\x0c\x0c\x0b\x09\x0a\x0b\x0a\x08\x09\x0c\x0f\x0c\x0a\x0b\x0e\x0c\x09\x09\x0a\x0f\x13\x10\x0e\x10\x11\x12\x12\x11\x10\x11\x11\x12\x11\x0f\xff\xc0\x00\x11\x08\x00\x01\x00\x01\x03\x01"\x00\x02\x11\x01\x03\x11\x01\xff\xc4\x00\x1f\x00\x00\x01\x05\x01\x01\x01\x01\x01\x01\x00\x00\x00\x00\x00\x00\x00\x00\x01\x02\x03\x04\x05\x06\x07\x08\x09\x0a\x0b\xff\xda\x00\x0c\x03\x01\x00\x02\x11\x03\x11\x00\x3f\x00\xed\x21\xff\xd9')
        tmp_path = Path(tmp.name)

    # Chamada à função que interage com a IA (Passando o caminho do arquivo)
    # A IA é instruída a interpretar o texto junto com o fato de que um arquivo foi anexado.
    text = "Recibo de mercado com valor total de R$ 98,50"
    
    # OBSERVAÇÃO CRÍTICA: A chamada process_with_ai é async!
    # No Pytest, usamos asyncio.run para rodar funções assíncronas
    import asyncio
    
    # Aqui o teste falhará se a IA não retornar um JSON válido
    result = asyncio.run(process_with_ai(text=text, image_path=tmp_path))
    
    # Limpeza do arquivo temporário
    os.remove(tmp_path)
    
    # Verificação dos resultados esperados
    # A IA deve conseguir extrair pelo menos a categoria e o valor do contexto:
    assert result['categoria'] == "financeiro"
    assert result['tipo'] == "despesa"
    # Note que 'valor' deve ser um float válido
    assert 'valor' in result and isinstance(result['valor'], (int, float)) and result['valor'] > 0
    assert 'insight' in result


def test_ai_finance_photo_mocked(monkeypatch, tmp_path):
    """Testa o caminho com um cliente IA simulado (mock) para garantir parsing da resposta JSON."""
    process_with_ai = app.process_with_ai
    import asyncio
    from pathlib import Path

    # Criar arquivo de imagem mínimo
    f = tmp_path / "rcpt.jpg"
    f.write_bytes(b'\xff\xd8\xff\xd9')

    # Dummy types.Part
    class DummyPart:
        @staticmethod
        def from_uri(uri, mime_type='image/jpeg'):
            return ('part', uri, mime_type)

    class DummyTypes:
        Part = DummyPart

    # Fake response e client
    class FakeResponse:
        def __init__(self, text):
            self.text = text

    class FakeModels:
        def generate_content(self, model, contents):
            return FakeResponse('```json\n{"categoria":"financeiro","tipo":"despesa","valor":98.5,"titulo":"recibo","insight":"ok"}\n```')

    class FakeClient:
        def __init__(self):
            self.models = FakeModels()

    # Monkeypatch no app
    monkeypatch.setattr(app, 'GENAI_STYLE', 'new')
    monkeypatch.setattr(app, 'client', FakeClient())
    monkeypatch.setattr(app, 'types', DummyTypes)

    result = asyncio.run(process_with_ai(text="Recibo", image_path=f))

    assert result['categoria'] == "financeiro"
    assert result['tipo'] == "despesa"
    assert abs(result['valor'] - 98.5) < 1e-6
    assert result['insight'] == "ok"
