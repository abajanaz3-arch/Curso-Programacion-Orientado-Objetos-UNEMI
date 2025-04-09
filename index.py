
from src.bancos.banco import Banco
from src.dominios.dominio import Servicio, Cliente, Cajero

# Crear instancia banco
banco = Banco()

# Crear instancia servicios
deposito = Servicio("Depósito", 5)
retiro = Servicio("Retiro", 3)

# Crear clientes
cliente1 = Cliente("Ana", "Preferente")
cliente1.solicitar_servicio(deposito)

cliente2 = Cliente("Luis", "Normal")
cliente2.solicitar_servicio(retiro)

cliente3 = Cliente("María", "Preferente")
cliente3.solicitar_servicio(retiro)

# Crear cajeros
cajero1 = Cajero("Pedro", 1)

# Agregar clientes al banco
banco.agregar_cliente(cliente1)
banco.agregar_cliente(cliente2)
banco.agregar_cliente(cliente3)

# Mostrar clientes en espera
banco.mostrar_clientes_espera()

# Atender clientes
banco.atender_cliente(cajero1)
banco.atender_cliente(cajero1)

# Mostrar historial de transacciones
banco.mostrar_transacciones()

# Buscar cliente
busqueda = banco.buscar_cliente("Luis")
if busqueda:
    print(f"Cliente encontrado: {busqueda}")
else:
    print("Cliente no encontrado.")
