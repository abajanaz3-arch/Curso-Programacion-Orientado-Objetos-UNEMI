from src.tads.pila import Pila
from src.tads.cola import Cola

def probar_pila():
    print("Prueba de Pila")
    pila = Pila()
    pila.push(1)
    pila.push(2)
    pila.push(3)
    print("Top:", pila.top())
    print("Size:", pila.size())
    print("Pop:", pila.pop())
    print("Reverse:", pila.reverse().elementos)

def probar_cola():
    print("\nPrueba de Cola")
    cola = Cola()
    cola.push("A")
    cola.push("B")
    cola.push("C")
    print("Top:", cola.top())
    print("Size:", cola.size())
    print("Pop:", cola.pop())
    print("Reverse:", cola.reverse().elementos)

if __name__ == "__main__":
    probar_pila()
    probar_cola()
