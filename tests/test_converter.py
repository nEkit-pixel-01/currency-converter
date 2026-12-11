import converter
from converter import convert
import pytest
import requests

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

def test_get_rate_timeout_raises(monkeypatch):
    def fake_get(*args, **kwargs):
        raise requests.exceptions.Timeout
    monkeypatch.setattr(converter.requests, "get", fake_get)
    with pytest.raises(requests.exceptions.Timeout):
        converter.get_rate("USD", "EUR")
