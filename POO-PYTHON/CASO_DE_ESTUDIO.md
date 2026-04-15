# Caso de Estudio: Sistema de Gestión de Clientes y Tarifas de Envío

**Materia:** Programación Orientada a Objetos  
**Carrera:** Ingeniería en Sistemas / Tecnologías de la Información  
**Universidad:** UNEMI  
**Periodo:** Abril - Junio 2026

---

## 1. Descripción del Problema

Una empresa de logística y envíos necesita un sistema que permita:

1. **Registrar clientes** con sus datos personales y el monto asociado a sus envíos.
2. **Consultar tarifas de envío** según el peso del paquete, utilizando una tabla de rangos e intervalos de precios.
3. **Gestionar el flujo de atención** a clientes mediante estructuras de datos como **pilas** (LIFO) y **colas** (FIFO).

El sistema debe estar diseñado bajo los principios de la **Programación Orientada a Objetos (POO)**, aplicando conceptos fundamentales como clases, objetos, herencia, encapsulamiento y abstracción.

---

## 2. Objetivos de Aprendizaje

Al completar este ejercicio, el estudiante será capaz de:

- Identificar y diseñar **clases** con sus atributos y métodos.
- Aplicar el concepto de **herencia** entre clases.
- Implementar **tipos de datos abstractos** (TDA): vectores, matrices, pilas y colas.
- Manipular datos desde archivos **JSON** y aplicar búsquedas sobre diccionarios.
- Utilizar **algoritmos de ordenamiento** (burbuja y selección) dentro de un contexto POO.
- Interpretar y construir **diagramas de clases UML**.

---

## 3. Requerimientos Funcionales

### RF-01: Gestión de Personas y Clientes

| ID     | Requerimiento                                                                                         |
|--------|-------------------------------------------------------------------------------------------------------|
| RF-01a | El sistema debe permitir crear una **Persona** con: cédula, nombre, apellido y ciudad.                |
| RF-01b | El sistema debe permitir crear un **Cliente** que herede de Persona y agregue el atributo **monto**.  |
| RF-01c | Al imprimir un objeto Persona o Cliente, se debe mostrar su información en formato legible.           |

### RF-02: Estructuras de Datos (Tipos de Datos Abstractos)

| ID     | Requerimiento                                                                                              |
|--------|------------------------------------------------------------------------------------------------------------|
| RF-02a | El sistema debe manejar un **vector** de números aleatorios con un tope configurable.                      |
| RF-02b | El sistema debe manejar una **matriz** de N×N con números aleatorios.                                      |
| RF-02c | El sistema debe implementar una **pila** (LIFO) con operaciones: `apilar` y `desapilar`.                   |
| RF-02d | El sistema debe implementar una **cola** (FIFO) con operaciones: `encolar` y `desencolar`.                 |
| RF-02e | La pila y la cola deben respetar un **tope máximo** de elementos definido en la instanciación.             |
| RF-02f | El sistema debe permitir **presentar** el contenido de la pila y la cola en consola.                       |

### RF-03: Consulta de Tarifas por Peso

| ID     | Requerimiento                                                                                                      |
|--------|----------------------------------------------------------------------------------------------------------------------|
| RF-03a | El sistema debe **cargar** una tabla de tarifas desde un archivo JSON (`rango-intervalos-tarifas.json`).            |
| RF-03b | El sistema debe **buscar el precio** correspondiente a un peso dado, consultando el rango de intervalos.            |
| RF-03c | Para determinar el rango, el sistema debe **ordenar** las claves del diccionario y filtrar las menores o iguales al peso. |

### RF-04: Algoritmos de Ordenamiento

| ID     | Requerimiento                                                                                  |
|--------|------------------------------------------------------------------------------------------------|
| RF-04a | El sistema debe implementar el algoritmo de **Ordenamiento por Burbuja** sobre un arreglo.     |
| RF-04b | El sistema debe implementar el algoritmo de **Ordenamiento por Selección** sobre un arreglo.   |

---

## 4. Requerimientos No Funcionales

| ID      | Requerimiento                                                                                  |
|---------|------------------------------------------------------------------------------------------------|
| RNF-01  | El sistema debe estar desarrollado en **Python 3.x**.                                          |
| RNF-02  | El código debe seguir los principios de **POO**: encapsulamiento, herencia y abstracción.      |
| RNF-03  | Las tarifas se almacenan en formato **JSON** como fuente de datos externa.                     |
| RNF-04  | El proyecto debe contar con un **diagrama de clases UML** que represente el modelo del sistema.|

---

## 5. Tabla de Tarifas de Envío

Las tarifas se organizan por **rangos de peso** (en kg). Cada rango tiene un costo base y un precio de venta:

| Rango de Peso (kg) | Costo  | Precio |
|---------------------|--------|--------|
| 0.5 - 10            | 2,390  | 2,812  |
| 11 - 15             | 3,090  | 3,635  |
| 16 - 20             | 4,490  | 5,282  |
| 21 - 25             | 9,990  | 11,753 |

> **Ejemplo:** Si un paquete pesa **5 kg**, el sistema debe retornar un precio de **2,812**.

---

## 6. Modelo de Clases (Diagrama UML)

El sistema se compone de **tres clases** principales:

### Clase `Persona` (Clase Base)
- **Atributos:** `cedula`, `nombre`, `apellido`, `ciudad`
- **Métodos:** `__init__()`, `__str__()`
- **Rol:** Representa a cualquier persona del sistema con datos generales de identificación.

### Clase `Cliente` (Hereda de Persona)
- **Atributos adicionales:** `monto`
- **Métodos:** `__init__()`
- **Rol:** Representa a un cliente que realiza envíos. Hereda los datos personales de `Persona` y agrega el monto del envío.

### Clase `Tad` (Tipo de Dato Abstracto)
- **Atributos:** `tope`, `vector`, `matriz`, `pila`, `cola`, `dic_intervalos_tarifas`
- **Métodos principales:**
  - `cargar_vector()` / `cargar_matriz()` — Generación de datos aleatorios.
  - `apilar()` / `desapilar()` — Operaciones de pila (LIFO).
  - `encolar()` / `desencolar()` — Operaciones de cola (FIFO).
  - `cargar_rango_intervalos_tarifas()` — Lectura del archivo JSON.
  - `get_buscar_precio_para_peso(peso)` — Búsqueda de tarifa por peso.
  - `orden_por_burbuja()` / `orden_por_seleccion()` — Algoritmos de ordenamiento.
- **Rol:** Centraliza las estructuras de datos y los algoritmos del sistema.

### Relaciones entre Clases

```
┌──────────────┐         ┌──────────────┐
│   Persona    │◄────────│   Cliente    │
│──────────────│ herencia│──────────────│
│ - cedula     │         │ - monto      │
│ - nombre     │         └──────────────┘
│ - apellido   │
│ - ciudad     │
└──────────────┘

┌──────────────────────────┐       ┌──────────────┐
│          Tad             │ 0..*  │   Cliente    │
│──────────────────────────│◇─────►│              │
│ - pila: list             │       └──────────────┘
│ - cola: list             │
│ - vector: list           │
│ - dic_intervalos: dict   │
└──────────────────────────┘
```

> El diagrama UML completo se encuentra en: `model/diagrama_clases.puml`

---

## 7. Estructura del Proyecto

```
introduccion/
├── main.py                          # Punto de entrada del programa
├── tipo_datos_abstractos.py         # Clase Tad (estructuras de datos y algoritmos)
├── rango-intervalos-tarifas.json    # Datos de tarifas por peso (JSON)
├── CASO_DE_ESTUDIO.md               # Este documento
└── model/
    ├── cliente.py                   # Clases Persona y Cliente
    ├── diagrama_clases.puml         # Diagrama de clases UML (PlantUML)
    └── diagrama_secuencia.puml      # Diagrama de secuencia UML (PlantUML)
```

---

## 8. Conceptos de POO Aplicados

| Concepto            | Aplicación en el Proyecto                                                             |
|---------------------|---------------------------------------------------------------------------------------|
| **Clase**           | `Persona`, `Cliente` y `Tad` son clases que encapsulan datos y comportamiento.        |
| **Objeto**          | `cliente1`, `cliente2`, `tad` son instancias (objetos) creados a partir de las clases.|
| **Herencia**        | `Cliente` hereda de `Persona`, reutilizando sus atributos y métodos.                  |
| **Encapsulamiento** | Cada clase gestiona sus propios atributos internamente.                               |
| **Abstracción**     | La clase `Tad` abstrae operaciones complejas (pilas, colas, ordenamiento).            |
| **Polimorfismo**    | El método `__str__` permite representar distintos objetos como texto.                 |

---

## 9. Actividades Propuestas para el Estudiante

### Nivel Básico
1. Crear dos objetos de tipo `Cliente` con datos diferentes y mostrarlos en consola.
2. Apilar los clientes creados en la pila del TDA y presentar su contenido.
3. Consultar el precio de envío para paquetes de **3 kg**, **12 kg** y **22 kg**.

### Nivel Intermedio
4. Agregar un método `__str__` a la clase `Cliente` que incluya el monto en la representación.
5. Encolar 5 clientes y luego desencolarlos uno a uno, mostrando el orden de atención.
6. Generar un vector de 10 elementos y ordenarlo usando ambos algoritmos. Comparar resultados.

### Nivel Avanzado
7. Crear una nueva clase `Envio` que contenga un `Cliente`, un `peso` y calcule automáticamente el `precio` usando la tabla de tarifas.
8. Implementar validaciones: no permitir pesos negativos, cédulas duplicadas en la pila, o montos menores a cero.
9. Agregar un método que exporte la lista de clientes en la cola a un archivo JSON.

---

## 10. Ejemplo de Ejecución

```python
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
```

---

> **Nota para el docente:** Este caso de estudio está diseñado para ser desarrollado de forma progresiva durante las primeras semanas del curso, integrando los temas de clases, objetos, herencia, estructuras de datos y manejo de archivos.
