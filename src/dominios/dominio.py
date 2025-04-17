class Servicio:
    def __init__(self, nombre, duracion):
        self.nombre = nombre
        self.duracion = duracion

class Cliente:
    def __init__(self, nombre, tipo="Normal"):
        self.nombre = nombre
        self.tipo = tipo
        self.servicio = None

    def solicitar_servicio(self, servicio):
        self.servicio = servicio

    def __str__(self):
        return f"{self.nombre} ({self.tipo}) - Servicio: {self.servicio.nombre}"

class Cajero:
    def __init__(self, nombre, id):
        self.nombre = nombre
        self.id = id

    def atender_cliente(self, cliente):
        print(f"Cajero {self.nombre} atiende a {cliente.nombre}")

class Transaccion:
    def __init__(self, cliente, servicio, cajero, timestamp):
        self.cliente = cliente # instancia de tipo Clase
        self.servicio = servicio # instancia de tipo Clase
        self.cajero = cajero # instancia de tipo Clase
        self.timestamp = timestamp

    def __str__(self):
        return f"{self.timestamp} - {self.cajero.nombre} atendió a {self.cliente.nombre} ({self.servicio.nombre})"
