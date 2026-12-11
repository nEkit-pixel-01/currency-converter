import converter
from converter import convert
import pytest
import requests

class FakeResponse:
    def __init__(self, status_code, data):
        self.status_code = status_code
        self.data = data

    def raise_for_status(self):
        pass

    def json(self):
        return self.data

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

def test_get_rate_unknown_from_currency_raises(monkeypatch):
    monkeypatch.setattr(converter.requests, "get", lambda *args, **kwargs: FakeResponse(404, {}))
    with pytest.raises(ValueError, match = "XXX"):
        converter.get_rate("XXX", "USD")

def test_get_rate_unknown_to_currency_raises(monkeypatch):
    monkeypatch.setattr(converter.requests, "get", lambda *args, **kwargs: FakeResponse(200, {"rates": {"EUR": 0.9}}))
    with pytest.raises(ValueError, match = "XXX"):
        converter.get_rate("USD", "XXX")
