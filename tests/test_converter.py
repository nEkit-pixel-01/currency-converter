import converter
from converter import convert
import pytest

def test_convert_positive_amount(monkeypatch):
    monkeypatch.setattr(converter, "get_rate", lambda a, b: 2.5)
    result = convert(100, "USD", "EUR")
    assert result == 250.0

def test_convert_negative_amount_raises():
    with pytest.raises(ValueError):
        convert(-50, "USD", "RUB")

def test_convert_non_number_raises():
    with pytest.raises(ValueError):
        convert("сто", "USD", "KZT")