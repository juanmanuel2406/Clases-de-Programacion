import json


FILE = "currencies.json"

def _deserialize():
    with open(FILE,"r") as f:
        text = f.read()
        return json.loads(text)

def get_cuerrencies():
    currencies_data = _deserialize()
    return list(currencies_data.keys())

def get_currency(currency):
    currencies_data = _deserialize()
    try:
        return currencies_data[currency]
    except KeyError:
        return None

def test():
    print(get_cuerrencies())

if __name__ == '__main__':
    test()