import importlib.util
import pathlib
import pytest

# Load project module without manipulating sys.path directly
spec = importlib.util.spec_from_file_location(
    "app", pathlib.Path(__file__).resolve().parents[1] / "app.py"
)
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)

greet = app.greet


def test_greet():
    assert greet("Ana") == "Olá, Ana!"


def test_greet_strips_whitespace():
    assert greet("  João  ") == "Olá, João!"


def test_greet_empty_str_raises():
    with pytest.raises(ValueError):
        greet("")


def test_greet_whitespace_only_raises():
    with pytest.raises(ValueError):
        greet("   ")


def test_greet_none_raises_typeerror():
    with pytest.raises(TypeError):
        greet(None)


def test_greet_numeric_converted():
    assert greet(123) == "Olá, 123!"


def test_greet_unicode():
    assert greet("Élise") == "Olá, Élise!"
