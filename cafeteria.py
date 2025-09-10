import os

class RegistrosOs:
    def __init__(self):



class Clientes:
    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido
        self.producto=None
        self.cantidad=None
        self.priodad=None

class Productos:
    def __init__(self, nombre, cantidad):
        self.nombre = nombre
        self.cantidad = cantidad

class PrioridadProduccto:
    def __init__(self,prioridad):
        self.prioridad = prioridad
        self.urgente=True
        print("Urgente")
        self.urgente=False
        print("Normal")

while True:
    print(f" MENU ")
    print(" 1. Ingresar datos de compra. ")
    print(" 2. Ingresar producto. ")
    print(" 3. Salir.")
