class Stack: # Pila
    def __init__(self):
        self.items = []

    def push(self, item): #Apilar
        self.items.append(item)

    def pop(self): #Desapilar
        return self.items.pop() if self.items else None

    def peek(self):
        return self.items[-1] if self.items else None

    def is_empty(self):
        return len(self.items) == 0

class Queue: # Cola
    def __init__(self):
        self.items = []

    def enqueue(self, item): # Encolar
        self.items.append(item)

    def dequeue(self): # Desencolar
        return self.items.pop(0) if self.items else None

    def is_empty(self): #
        return len(self.items) == 0

    def __iter__(self):
        return iter(self.items)
