import datetime
from src.tads.tad import Queue, Stack
from src.dominios.dominio import Transaccion

class Banco:
    def __init__(self): # Constructor
        self.cola_normales = Queue() # Clase Cola
        self.cola_preferentes = Queue() # Clase Cola
        self.pila_transacciones = Stack() # Clase Pila

    def agregar_cliente(self, cliente):
        if cliente.tipo == "Preferente":
            self.cola_preferentes.enqueue(cliente)
        else:
            self.cola_normales.enqueue(cliente)

    def atender_cliente(self, cajero):
        if not self.cola_preferentes.is_empty():
            cliente = self.cola_preferentes.dequeue()
        elif not self.cola_normales.is_empty():
            cliente = self.cola_normales.dequeue()
        else:
            print("No hay clientes en espera.")
            return

        cajero.atender_cliente(cliente)
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        transaccion = Transaccion(cliente, cliente.servicio, cajero, timestamp)
        self.pila_transacciones.push(transaccion)

    def buscar_cliente(self, nombre):
                       # Concatenar listados (colas) de clientes
        for cliente in list(self.cola_preferentes) + list(self.cola_normales):
            if cliente.nombre == nombre:
                return cliente
        return None

    def mostrar_clientes_espera(self):
        print("\nPreferentes:")
        for c in self.cola_preferentes:
            print(c)
        print("\nNormales:")
        for c in self.cola_normales:
            print(c)

    def mostrar_transacciones(self):
        print("\nHistorial de Transacciones:")
        if self.pila_transacciones.is_empty():
            print("Sin transacciones registradas.")
        else:
            for transaccion in reversed(self.pila_transacciones.items):
                print(transaccion)
