import converter
from converter import convert

def test_convert_positive_amount(monkeypatch):
    monkeypatch.setattr(converter, "get_rate", lambda a, b: 2.5)
    result = convert(100, "USD", "EUR")
    assert result == 250.0

def test_convert_negative_amount_return_none():
    result = convert(-50, "USD", "RUB")
    assert result is None

def test_convert_non_number_return_none():
    result = convert("сто", "USD", "KZT")
    assert result is None