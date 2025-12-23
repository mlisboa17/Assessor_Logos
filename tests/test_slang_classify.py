import importlib.util
import pathlib

spec = importlib.util.spec_from_file_location(
    "src.brain", pathlib.Path(__file__).resolve().parents[1] / "src" / "brain.py"
)
brain = importlib.util.module_from_spec(spec)
spec.loader.exec_module(brain)

classify_slang = brain.classify_slang
DICIONARIO_LOGOS = brain.DICIONARIO_LOGOS


def test_examples():
    r = classify_slang("Paguei a luz hoje", DICIONARIO_LOGOS)
    assert r["termo"] == "luz"
    assert r["id"] == 1
    assert r["tipo"] == "DESPESA" or r["tipo"] == "DESPESA"  # ensure it's recognized

    r = classify_slang("Tô liso demais", {"itens": [{"id": 32, "categoria": "sem dinheiro", "termos": ["liso"], "tipo": "DINHEIRO_GERAL"}]})
    assert r == {"id": 32, "tipo": "DINHEIRO_GERAL", "categoria": "sem dinheiro", "termo": "liso"}

    r = classify_slang("Pingou um dinheiro na conta", DICIONARIO_LOGOS)
    assert r["termo"] in ("caiu", "pingou")
    assert r["tipo"] in ("RECEITA",)

    r = classify_slang("Comprei umas coisas", {"itens": [{"id": 20, "categoria": "compra genérica", "termos": ["coisa", "coisas"], "tipo": "DESPESA"}]})
    assert r == {"id": 20, "tipo": "DESPESA", "categoria": "compra genérica", "termo": "coisas"}

    r = classify_slang("Não gastei nada hoje", DICIONARIO_LOGOS)
    assert r == {"id": None, "tipo": "não identificado", "categoria": "não identificado", "termo": None}
