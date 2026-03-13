from fastapi import FastAPI
from pydantic import BaseModel
import json
app = FastAPI(
	title="API de Programación Agéntica - EPII Diurno",
        description="Elaborado por Juan Alarcon",
        version="1.0.0.",
        contact={
                "name": "Juan Alarcon",
                "email": "jpalarconr8@ul.edu.co",
        }
)
@app.get("/")
def initialEndPoint():
        return {"message":"Hola mundo"}

@app.get("/exercise1")
def exercise1():
        nombre = "Juan Alarcon"
        return {"Exercise": 1, "Value": nombre}

@app.get("/exercise2/{num1}/{num2}")
def exercise2(num1:int, num2:int):
        suma = f"{num1} mas {num2} es {num1+num2}"
        return {"Exercise": 2, "Value": suma}

@app.get("/exercise3/{num}")
def exercise3(num : int):
	mensaje = f"{num} no es par" 
	if num%2==0:
		mensaje = f"{num} es par"
	
	return {"Exercise": 3, "Value": mensaje}
 
@app.get("/exercise4")
def exercise4():
	lista = ["Manzana", "Pera", "Naranja", "Mandarina"]
	mensaje = []
	for li in lista:
		mensaje.append(li)
	return {"Exercise": 4, "Value": mensaje}

@app.get("/exercise5/{num1}/{num2}")
def exercise5(num1: int, num2: int):
        multiplicacion = f"{num1} por {num2} es {num1*num2}"

        return {"Exercise": 5, "Value": multiplicacion}		
		 
@app.get("/exercise6")
def exercise6():
	persona = {
    	"nombre": "Juan Alarcon",
    	"edad": 20,
    	"ciudad": "Barranquilla"
	}
	
	persona["Profesion"] = "Ing. de sistemas"
	return {"Exercise": 6, "Value": persona}

@app.get("/exercise7")
def exercise7():
    persona = {
        "nombre": "Juan Alarcon",
        "edad": 20,
        "ciudad": "Barranquilla"
    }

    persona["Profesion"] = "Ing. de sistemas"

    return {"Exercise": 7, "Value": list(persona.keys())}

@app.get("/exercise8")
def exercise8():
    class Producto:
        def __init__(self, nombre, precio, cantidad):
            self.nombre = nombre
            self.precio = precio
            self.cantidad = cantidad

    p = Producto("Laptop", 2500000, 5)
    return {"Exercise": 8, "Value": {"nombre": p.nombre, "precio": p.precio, "cantidad": p.cantidad}}

@app.get("/exercise9/{num}")
def exercise9(num: int):
    try:
        resultado = 100 / num
        return {"Exercise": 9, "Value": f"100 / {num} = {resultado}"}
    except ZeroDivisionError:
        return {"Exercise": 9, "Value": "Error: no se puede dividir entre cero"}

@app.get("/exercise10")
def exercise10():
    lista = list(range(1, 11))
    return {"Exercise": 10, "Value": lista}

@app.get("/exercise11")
def exercise11():
    lista = [1, 2, 3, 4, 5]
    duplicada = [x * 2 for x in lista]
    return {"Exercise": 11, "Value": duplicada}

@app.get("/exercise12/{num1}/{num2}")
def exercise12(num1: int, num2: int):
    mayor = num1 if num1 > num2 else num2
    return {"Exercise": 12, "Value": f"El mayor entre {num1} y {num2} es {mayor}"}

@app.get("/exercise13")
def exercise13():
    try:
        with open("archivo.txt", "r") as f:
            contenido = f.read()
        return {"Exercise": 13, "Value": contenido}
    except FileNotFoundError:
        return {"Exercise": 13, "Value": "Error: archivo no encontrado"}

@app.get("/exercise14")
def exercise14():
    persona = {
        "nombre": "Juan Alarcon",
        "edad": 20,
        "ciudad": "Barranquilla"
    }
    json_str = json.dumps(persona, ensure_ascii=False)
    return {"Exercise": 14, "Value": json_str}

