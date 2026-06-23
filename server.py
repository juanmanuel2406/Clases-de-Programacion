from flask import Flask, jsonify, request
from data import get_cuerrencies
from data import get_currency
import json

app = Flask(__name__)

@app.route("/monedas",methods = {"GET"})
def obtener_Monedas():
    monedas = get_cuerrencies()
    response = {'monedas':monedas}
    return jsonify(response)

@app.route("/cotizacion",methods = {"GET"})
def obtener_Cotizacion():
    
    codigo = request.args.get("codigo")
    if codigo is None:
        return jsonify({"Error":"Tenes que pasarme el Codigo"}),400
    
    cotizacion = get_currency(codigo)
    
    if cotizacion is None:
        return jsonify({"Error":"Tenes que pasarme uno que si Exista"}),404
    
    response = {codigo:cotizacion}
    return jsonify(response)

@app.route("/cotizacion",methods = {"POST"})
def obtener_Cotizacion_post():
    
    body = json.loads(request.get_json())
    
    try:
        codigo = body["codigo"]
    except KeyError:
        return jsonify({"Error":"Tenes que pasarme el Codigo"}),400
    
    if codigo is None:
        return jsonify({"Error":"Tenes que pasarme el Codigo"}),400
    
    cotizacion = get_currency(codigo)
    
    if cotizacion is None:
        return jsonify({"Error":"Tenes que pasarme uno que si Exista"}),404
    
    response = {codigo:cotizacion}
    return jsonify(response)


if __name__ == '__main__':
    app.run()