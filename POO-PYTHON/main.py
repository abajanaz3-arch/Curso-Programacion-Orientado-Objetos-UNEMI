from tipo_datos_abstractos import Tad
from model.cliente import Cliente

# Crear el TDA con tope de 5 elementos
tad = Tad(5)

# Crear clientes
cliente1 = Cliente('0926400615', 'Ernesto', 'Guaman', 'Milagro', 1000)
cliente2 = Cliente('0989999888', 'Juan', 'Perez', 'Cuenca', 500)

# Apilar clientes
tad.apilar(cliente1)
tad.apilar(cliente2)

# Presentar pila
tad.presentar_pila()
# Salida:
# 0926400615:Ernesto Guaman: Milagro
# 0989999888:Juan Perez: Cuenca

# Consultar tarifa por peso
tad.cargar_rango_intervalos_tarifas()
valor = tad.get_buscar_precio_para_peso(5)
print(f"Precio para 5 kg: {valor['price']}")
# Salida: Precio para 5 kg: 2812
