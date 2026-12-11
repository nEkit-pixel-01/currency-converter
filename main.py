from fastapi import FastAPI, HTTPException, Query
from converter import convert, list_currencies
from db import save_conversion, get_history      # 1. новый импорт
import requests

app = FastAPI()

@app.get("/convert")
def convert_endpoint(amount: float, from_currency: str, to_currency: str):
    try:
        result = convert(amount, from_currency, to_currency)
    except ValueError as e:
        raise HTTPException(status_code = 400, detail = str(e))
    except requests.RequestException:
        raise HTTPException(status_code = 503, detail = "Сервис курсов недоступен")
    save_conversion(from_currency, to_currency, amount, result)
    return {"result": result}

@app.get("/currencies")
def currencies_endpoint():
    try:
        currencies = list_currencies()
    except requests.RequestException:
        raise HTTPException(status_code = 503, detail = "Сервис курсов недоступен")
    return {"currencies": currencies}

@app.get("/history")                              # 3. новый эндпоинт
def history_endpoint(limit: int = Query(10, ge = 1, le = 100)):
    return {"history": get_history(limit)}
