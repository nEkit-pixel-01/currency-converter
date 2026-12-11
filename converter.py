import requests

def get_rate(from_currency, to_currency):
    response = requests.get(f"https://api.exchangerate-api.com/v4/latest/{from_currency}", timeout = 5)
    if response.status_code == 404:
        raise ValueError(f"Неизвестная исходная валюта: {from_currency}")
    response.raise_for_status()
    data = response.json()
    if to_currency not in data["rates"]:
        raise ValueError(f"Неизвестная валюта назначения: {to_currency}")
    return data["rates"][to_currency]

def convert(amount, from_currency, to_currency):
    if not isinstance(amount, (int, float)):
        raise ValueError("Сумма должна быть числом")
    if amount < 0:
        raise ValueError("Сумма не может быть отрицательной")
    rate = get_rate(from_currency, to_currency)
    result = amount * rate
    return round(result, 2)

def list_currencies():
    response = requests.get("https://api.exchangerate-api.com/v4/latest/USD", timeout = 5)
    response.raise_for_status()
    data = response.json()
    return sorted(data["rates"].keys())

if __name__ == "__main__":
    try:
        print("Доступные валюты:", list_currencies())
        amount = float(input("Введите сумму: "))
        from_curr = input("Из какой валюты: ").upper()
        to_curr = input("В какую валюту: ").upper()
        result = convert(amount, from_curr, to_curr)
        print(f"Результат: {result}")
    except ValueError as e:
        print(f"Ошибка: {e}")
    except requests.RequestException as e:
        print(f"Сервис курсов недоступен: {e}")