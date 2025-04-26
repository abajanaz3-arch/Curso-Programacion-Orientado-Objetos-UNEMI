# Ejercicios 06
Se decidió implementar el TDA_PADRÓN_2025 para las próximas votaciones. La estructura de datos del TDA es la siguiente:

    Fecha de última actualización:
	TDA_FECHA (última actualización del padrón) AÑO/MES/DIA
	Lista de provincias:
    TDA_LISTA_PROVINCIAS.
    Cada elemento tiene:
        Provincia (clave de ordenamiento de la lista)
        Lista de votantes:
            TDA_LISTA_VOTANTES. Cada elemento tiene:
                DNI (clave de la lista)
                Apellido y nombre
                Código lugar de votación
                Mesa votación

Lista de lugares de votación:
TDA_LISTA_LUGARES. Cada elemento tiene:
•	Código lugar de votación (clave de la lista)
•	Dirección
    Localidad

Dado el TDA_PADRÓN_2025, desarrollar la primitiva llamada “Consultar_Lugar_Votacion” que recibe como parámetro una variable provincia y el DNI de un votante, y devuelve una variable booleana que indica si encontró al votante y un registro con la dirección, localidad y mesa donde votará esa persona.
