import requests

def menu():
    print("1- Monedas")
    print("2- Cotizaciones")
    print("3- Cotizaciones")
    return int(input().strip())

if __name__ == '__main__':
    opcion = menu()
    match opcion:
        case 1:
            response = requests.get("http://127.0.0.1:5000/monedas")
            print(response.status_code)
            print(response.json())
        case 2:
            code = input("Ingrese el Codigo de Moneda \n").strip()
            url = "http://127.0.0.1:5000/cotizacion?codigo={}".format(code)
            response = requests.get(url)
            print(response.status_code)
            print(response.json())
        case 3:
            code = input("Ingrese el Codigo de Moneda \n").strip()
            url = "http://127.0.0.1:5000/cotizacion"
            body = "{" + '"codigo": ' + '""' + code + '"}'
            response = requests.post(url,json=body)
            print(response.status_code)
            print(response.json())

