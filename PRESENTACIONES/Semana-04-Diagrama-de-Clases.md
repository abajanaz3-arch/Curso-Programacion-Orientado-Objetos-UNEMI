# Semana 4 — Diagramas de Clases UML: Diseñar antes de codificar

> **Unidad 1 · Tema 4** — Definiciones de la POO  
> Programación Orientada a Objetos — UNEMI  
> Lsi. Daniel Vera Paredes, Msc.

---

## 🎯 Objetivo de aprendizaje

Al finalizar esta clase, usted será capaz de **diseñar un sistema orientado a objetos** usando diagramas de clases UML: identificar clases, definir atributos y métodos, establecer relaciones con su cardinalidad, y traducir el diagrama a código Python.

---

## Antes de empezar — ¿Qué pasaría si construimos sin planificar?

> Imaginen que les piden construir un edificio de 5 pisos. ¿Empezarían a poner ladrillos directamente? Obviamente no. Primero necesitan un **plano arquitectónico**: dónde van las columnas, las paredes, las escaleras, la instalación eléctrica.
>
> ¿Qué pasa si empiezan sin plano? Quizás el primer piso sale bien. Pero al tercer piso descubren que las columnas no soportan el peso. Hay que **demoler y empezar de nuevo**. Semanas de trabajo perdidas.
>
> En software pasa **exactamente** lo mismo. Un error de diseño descubierto en la planificación se corrige en **minutos** (borras y redibujas). El mismo error descubierto en el código puede costar **semanas** de retrabajo.
>
> El "plano arquitectónico" del software se llama **Diagrama de Clases UML**.

---

## 1. ¿Qué es UML?

**UML** (*Unified Modeling Language*) es un lenguaje visual estándar para modelar sistemas de software. No es código — es un conjunto de diagramas que comunican **la estructura y el comportamiento** de un sistema.

El **diagrama de clases** es el más importante en POO. Muestra:

- Las **clases** del sistema (con sus atributos y métodos)
- Las **relaciones** entre ellas
- La **cardinalidad** (cuántos objetos participan en cada relación)

> **Beneficio concreto:** en una entrevista de trabajo le pedirán que "diagrame la solución antes de codificarla". Si domina UML, tiene una ventaja sobre otros candidatos.

---

## 2. Representación de una clase en UML

Cada clase se dibuja como un rectángulo dividido en **3 secciones**:

```
┌──────────────────────────┐
│       NombreClase        │   ← Nombre (PascalCase)
├──────────────────────────┤
│ - nombre: string         │   ← Atributos (visibilidad nombre: tipo)
│ - edad: int              │
│ # email: string          │
├──────────────────────────┤
│ + getNombre(): string    │   ← Métodos (visibilidad nombre(): retorno)
│ + setEdad(e: int): void  │
│ + presentarse(): string  │
└──────────────────────────┘
```

### Modificadores de visibilidad

| Símbolo UML | Nombre | Significado | Equivalente en Python |
|:-----------:|--------|-------------|----------------------|
| `+` | **public** | Accesible desde cualquier parte | `self.nombre` |
| `-` | **private** | Solo dentro de la propia clase | `self.__nombre` |
| `#` | **protected** | La clase y sus hijas | `self._nombre` |

### Del diagrama al código — Ejemplo paso a paso

**Diagrama UML:**
```
┌──────────────────────────┐
│        Estudiante         │
├──────────────────────────┤
│ - nombre: string         │
│ - edad: int              │
│ # matricula: string      │
├──────────────────────────┤
│ + presentarse(): string  │
│ + es_mayor_edad(): bool  │
└──────────────────────────┘
```

**Código Python equivalente:**
```python
class Estudiante:
    def __init__(self, nombre: str, edad: int, matricula: str):
        self.__nombre = nombre        # - (private)  → __
        self.__edad = edad            # - (private)  → __
        self._matricula = matricula   # # (protected) → _

    def presentarse(self) -> str:     # + (public)
        return f"Soy {self.__nombre}, matrícula {self._matricula}"

    def es_mayor_edad(self) -> bool:  # + (public)
        return self.__edad >= 18
```

> **Regla de traducción rápida:**  
> UML `+` → Python `self.atributo`  
> UML `-` → Python `self.__atributo`  
> UML `#` → Python `self._atributo`

### 🧠 Pausa para pensar

> Mire el diagrama de arriba. ¿Por qué `nombre` y `edad` son privados (`-`) pero `presentarse()` es público (`+`)?
>
> Porque los datos se **protegen** (encapsulamiento) y los métodos se **exponen** como interfaz pública. Es exactamente lo que vimos en la semana 2.

---

## 3. Cardinalidad — ¿Cuántos objetos participan?

La cardinalidad se escribe en cada extremo de una relación e indica cuántos objetos de cada clase están involucrados.

| Notación | Significado | Ejemplo |
|:--------:|-------------|---------|
| `1` | Exactamente uno | Un pedido tiene exactamente 1 cliente |
| `0..1` | Cero o uno (opcional) | Un empleado puede tener 0 o 1 jefe directo |
| `*` o `0..*` | Cero o muchos | Un cliente puede tener 0 o muchos pedidos |
| `1..*` | Uno o más (al menos uno) | Un pedido tiene al menos 1 detalle |
| `5..11` | Entre 5 y 11 | Un equipo tiene entre 5 y 11 jugadores |

### ¿Cómo se lee un diagrama con cardinalidad?

```
┌──────────┐  1        *  ┌──────────┐
│  Cliente  │─────────────│  Pedido  │
└──────────┘              └──────────┘

Lectura: "Un Cliente tiene muchos (*) Pedidos.
          Cada Pedido pertenece a exactamente 1 Cliente."
```

### ⚡ Desafío relámpago

> ¿Qué cardinalidad pondría en cada caso?
> 1. Un **Docente** dicta ______ **Materias**. Una **Materia** es dictada por ______ **Docente(s)**.
> 2. Un **Estudiante** tiene ______ **Matrícula**. Una **Matrícula** pertenece a ______ **Estudiante**.
> 3. Un **Chat de WhatsApp** tiene ______ **Mensajes**. Un **Mensaje** pertenece a ______ **Chat**.

---

## 4. Las 6 relaciones entre clases — De la más débil a la más fuerte

Esta es la sección más importante de toda la clase. Hay **6 tipos de relaciones**, ordenadas de menor a mayor acoplamiento. Para cada una le doy: la definición, el símbolo UML, el código Python, y la **pregunta clave** para identificarla.

```
DÉBIL ─────────────────────────────────────────── FUERTE

Dependencia → Asociación → Agregación → Composición → Herencia → Realización
  (usa)         (conoce)     (tiene)      (contiene)    (es un)    (implementa)
```

---

### 4.1 Dependencia — "usa temporalmente"

Una clase **usa** a otra de forma momentánea (como parámetro de un método). Si la clase usada cambia, la otra puede verse afectada.

**UML:** línea punteada con flecha `- - - ▶`

```
┌──────────┐              ┌──────────┐
│  Pedido  │ - - - - - ─► │  Logger  │
└──────────┘    «usa»     └──────────┘
```

```python
class Logger:
    def registrar(self, mensaje: str):
        print(f"[LOG] {mensaje}")

class Pedido:
    def procesar(self, logger: Logger):    # usa Logger pero NO lo almacena
        # ... lógica del pedido ...
        logger.registrar("Pedido procesado")
```

> **Pregunta clave:** *"¿La clase A almacena una referencia a B?"*  
> Si la respuesta es **NO**, es dependencia.

---

### 4.2 Asociación — "conoce y se relaciona"

Dos clases tienen una relación permanente, pero **ninguna es parte de la otra**. Ambas pueden existir independientemente.

**UML:** línea sólida `──────`

```
┌──────────┐              ┌──────────┐
│ Profesor │──── dicta ───│  Curso   │
└──────────┘              └──────────┘
```

```python
class Curso:
    def __init__(self, nombre):
        self.nombre = nombre

class Profesor:
    def __init__(self, nombre):
        self.nombre = nombre
        self.cursos = []          # asociación: CONOCE sus cursos

    def asignar_curso(self, curso: Curso):
        self.cursos.append(curso)
```

> **Pregunta clave:** *"¿Ambos pueden existir sin el otro?"*  
> Si la respuesta es **SÍ**, es asociación.

#### Asociación reflexiva (una clase se relaciona consigo misma)

```
       ┌───────────┐
       │  Empleado  │
       └─────┬──────┘
             │ supervisa
             └───► (a otro Empleado)
```

```python
class Empleado:
    def __init__(self, nombre):
        self.nombre = nombre
        self.supervisor = None       # otro Empleado (o nadie)
        self.subordinados = []       # lista de Empleados
```

---

### 4.3 Agregación — "tiene, pero las partes son independientes"

Una clase **contiene** a otra, pero la contenida **puede existir por sí sola**.

**UML:** rombo **vacío** `◇──────`

```
┌──────────────┐ ◇─────────── ┌──────────────┐
│  Universidad │              │  Estudiante  │
└──────────────┘              └──────────────┘
```

```python
class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre

class Universidad:
    def __init__(self, nombre):
        self.nombre = nombre
        self.estudiantes = []

    def inscribir(self, estudiante: Estudiante):
        self.estudiantes.append(estudiante)
```

> **Pregunta clave:** *"Si el 'todo' se destruye, ¿las partes sobreviven?"*  
> Si la **UNEMI** cierra, ¿los estudiantes dejan de existir? **No.** Pueden ir a otra universidad. Eso es **agregación**.

---

### 4.4 Composición — "contiene, y las partes NO existen sin el todo"

Como la agregación, pero las partes **dependen completamente** del todo. Si el todo se destruye, las partes desaparecen con él.

**UML:** rombo **lleno** `◆──────`

```
┌──────────────┐ ◆─────────── ┌──────────────┐
│   Factura    │              │   Detalle    │
└──────────────┘              └──────────────┘
```

```python
class Factura:
    def __init__(self, numero):
        self.numero = numero
        self.__detalles = []      # los detalles SON PARTE de la factura

    def agregar_item(self, producto: str, cantidad: int, precio: float):
        detalle = {               # el detalle se CREA dentro de la factura
            "producto": producto,
            "cantidad": cantidad,
            "subtotal": cantidad * precio
        }
        self.__detalles.append(detalle)

    # Si eliminamos la factura, los detalles desaparecen con ella
```

> **Pregunta clave:** *"¿Tiene sentido que la parte exista sin el todo?"*  
> ¿Una línea de detalle sin factura? **No.** Eso es **composición**.

### Resumen: Agregación vs. Composición

| | Agregación ◇ | Composición ◆ |
|--|:---:|:---:|
| **Relación** | "tiene" (débil) | "está compuesto por" (fuerte) |
| **Partes existen solas** | ✅ Sí | ❌ No |
| **Si el todo se elimina** | Partes sobreviven | Partes se eliminan |
| **Ejemplo 1** | Universidad ◇── Estudiante | Factura ◆── Detalle |
| **Ejemplo 2** | Equipo ◇── Jugador | Casa ◆── Habitación |
| **Ejemplo 3** | Playlist ◇── Canción | Pedido ◆── LineaPedido |

### 🧠 Pausa para pensar

> Clasifique como **agregación** o **composición**:
> 1. Un **Auto** y su **Motor**
> 2. Un **Hospital** y sus **Doctores**
> 3. Un **Correo electrónico** y sus **Archivos adjuntos**
> 4. Una **Orquesta** y sus **Músicos**
>
> **Pista:** pregúntese siempre: *"¿la parte puede existir sin el todo?"*

---

### 4.5 Generalización (Herencia) — "es un tipo de"

Una clase hija **hereda** todos los atributos y métodos de la clase padre, y puede agregar o modificar comportamiento.

**UML:** línea con triángulo vacío `──▷`

```
       ┌────────────┐
       │   Animal   │         ← Clase padre (superclase)
       └──────▲─────┘
              │
     ┌────────┴────────┐
     │                 │
┌─────────┐      ┌─────────┐
│  Perro  │      │  Gato   │  ← Clases hijas (subclases)
└─────────┘      └─────────┘
```

```python
class Animal:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def hablar(self):
        pass  # cada animal lo implementa

class Perro(Animal):
    def hablar(self):
        return "¡Guau!"

class Gato(Animal):
    def hablar(self):
        return "¡Miau!"
```

> **Pregunta clave:** *"¿Puedo decir 'X es un tipo de Y'?"*  
> Perro **es un** Animal ✅ → Herencia  
> Motor **es un** Auto ❌ → Motor es **parte de** Auto → Composición

---

### 4.6 Realización (Interfaz) — "se compromete a implementar"

Una clase que se compromete a implementar **todos los métodos** definidos en una interfaz (contrato).

**UML:** línea punteada con triángulo vacío `╌╌▷`

```
    ┌──────────────────────────┐
    │     <<interface>>        │
    │      SistemaPago         │
    ├──────────────────────────┤
    │ + consultar_saldo(): float│
    │ + pagar(monto): bool     │
    └────────────▲─────────────┘
                 ┆
        ┌────────┴────────┐
        ┆                 ┆
┌───────┴──────┐  ┌───────┴──────┐
│TarjetaCredito│  │  PayPal      │
└──────────────┘  └──────────────┘
```

```python
from abc import ABC, abstractmethod

class SistemaPago(ABC):
    @abstractmethod
    def consultar_saldo(self) -> float:
        pass

    @abstractmethod
    def pagar(self, monto: float) -> bool:
        pass

class TarjetaCredito(SistemaPago):
    def __init__(self, saldo):
        self.__saldo = saldo

    def consultar_saldo(self) -> float:
        return self.__saldo

    def pagar(self, monto: float) -> bool:
        if monto <= self.__saldo:
            self.__saldo -= monto
            return True
        return False

class PayPal(SistemaPago):
    def __init__(self, email, saldo):
        self.__email = email
        self.__saldo = saldo

    def consultar_saldo(self) -> float:
        return self.__saldo

    def pagar(self, monto: float) -> bool:
        if monto <= self.__saldo:
            self.__saldo -= monto
            return True
        return False
```

> **Pregunta clave:** *"¿La clase define QUÉ hacer pero no CÓMO?"*  
> Si es un contrato que otros deben cumplir → es una **interfaz** (realización).

---

### Mapa visual de todas las relaciones

```
Relación          Símbolo        Fuerza    Pregunta clave          Ejemplo

Dependencia       - - - ▶        Débil     ¿La usa sin guardar?    Pedido usa Logger
Asociación        ─────────      Media     ¿Ambos viven solos?     Profesor ── Curso
Agregación        ◇─────────     Media+    ¿Parte sobrevive sola?  Universidad ◇── Estudiante
Composición       ◆─────────     Fuerte    ¿Parte muere con todo?  Factura ◆── Detalle
Generalización    ────────▷      Herencia  ¿X es un tipo de Y?     Animal ◁── Perro
Realización       ╌╌╌╌╌╌╌╌▷     Contrato  ¿Define contrato?       SistemaPago ◁╌╌ Tarjeta
```

---

## 5. Caso de estudio completo — Sistema de Gestión de Pedidos

Apliquemos **todo** lo aprendido en un caso real, siguiendo el método de 5 pasos.

### Paso 1 — Leer los requisitos (subrayando sustantivos y verbos)

> 1. Un **cliente** puede realizar varios **pedidos**.
> 2. Cada **pedido** está formado por varias **líneas de pedido** (cada una referencia un **producto**).
> 3. Existen dos tipos de clientes:
>    - **Cliente Personal** → paga con **tarjeta de crédito**.
>    - **Cliente Corporativo** → paga con **contrato** y tiene un límite de crédito.
> 4. Los **vendedores** atienden a clientes corporativos (1 vendedor por cliente corporativo).
> 5. Entre los vendedores hay un **jefe** que puede tener vendedores a cargo.

### Paso 2 — Identificar clases (de los sustantivos)

| Sustantivo | ¿Es una clase? | Justificación |
|-----------|:-:|---------------|
| Cliente | ✅ | Entidad principal |
| Pedido | ✅ | Entidad con atributos propios |
| Línea de pedido | ✅ | Detalle de cada pedido |
| Producto | ✅ | Entidad independiente |
| Cliente Personal | ✅ | Tipo específico de Cliente |
| Cliente Corporativo | ✅ | Tipo específico de Cliente |
| Tarjeta de Crédito | ✅ | Implementa interfaz de pago |
| Contrato | ✅ | Implementa interfaz de pago |
| Vendedor | ✅ | Relación reflexiva (jefe-subordinado) |

### Paso 3 — Identificar relaciones (de los verbos y conectores)

| Relación | Tipo | Cardinalidad | Justificación |
|----------|------|:------------:|---------------|
| Cliente → Pedido | Asociación | 1 → * | Un cliente puede tener muchos pedidos |
| Pedido → DetallePedido | **Composición** ◆ | 1 → 1..* | Sin pedido, los detalles no existen |
| DetallePedido → Producto | Asociación | * → 1 | Cada detalle referencia un producto |
| ClientePersonal → Cliente | **Herencia** ▷ | — | "Es un tipo de" cliente |
| ClienteCorporativo → Cliente | **Herencia** ▷ | — | "Es un tipo de" cliente |
| TarjetaCredito → SistemaPago | **Realización** ◁╌╌ | — | Implementa la interfaz |
| Contrato → SistemaPago | **Realización** ◁╌╌ | — | Implementa la interfaz |
| Vendedor → ClienteCorp. | Asociación | 1 → * | Un vendedor atiende varios clientes corp. |
| Vendedor → Vendedor | **Reflexiva** | 1 → * | Un jefe supervisa a varios vendedores |

### Paso 4 — Diagrama de Clases

```
                        ┌────────────────────────────┐
                        │      <<interface>>          │
                        │       SistemaPago           │
                        ├────────────────────────────┤
                        │ + consultarSaldo(): float   │
                        │ + pagar(monto): bool        │
                        └──────────────▲─────────────┘
                            ┆                    ┆
                 ┌──────────┴───┐      ┌─────────┴─────────┐
                 │TarjetaCredito│      │     Contrato       │
                 │──────────────│      │───────────────────│
                 │ - numero     │      │ - numero           │
                 │ - saldo      │      │ - limiteCredito    │
                 └──────────────┘      └───────────────────┘


       ┌───────────────────────┐
       │       Cliente         │
       │───────────────────────│
       │ - nombre: string      │
       │ - direccion: string   │
       │───────────────────────│
       │ + agregarPedido()     │
       └───────────▲───────────┘
             ┌─────┴──────┐
    ┌────────┴───────┐ ┌──┴──────────────────┐
    │ClientePersonal │ │ ClienteCorporativo   │
    │────────────────│ │─────────────────────│
    │ - tarjeta      │ │ - contrato          │    1        *    ┌────────────┐
    └────────────────┘ │ - vendedor          │──────────────────│  Vendedor  │
                       └─────────────────────┘                  │────────────│
                               │                                │ - nombre   │
                          1    │                                │────────────│
                               │ *                              │ - jefe     │──┐
                       ┌───────┴────────┐                       │-subordinad.│  │
                       │     Pedido     │                       └────────────┘  │
                       │────────────────│                             ▲         │
                       │ - fecha        │                             └─────────┘
                       │ - numero       │                          (reflexiva)
                       │────────────────│
                       │ + total()      │
                       └───────┬────────┘
                          1    │
                               │ 1..*
                       ┌───────┴────────┐              ┌───────────┐
                       │ DetallePedido  │──────────────│  Producto  │
                       │────────────────│   *      1   │───────────│
                       │ - cantidad     │              │ - nombre   │
                       │ - precioUnit.  │              │ - precio   │
                       │────────────────│              └───────────┘
                       │ + subtotal()   │
                       └────────────────┘
```

### Paso 5 — De diagrama a código Python

```python
from abc import ABC, abstractmethod

# ══════════════════════════════════════
# INTERFAZ (Realización)
# ══════════════════════════════════════
class SistemaPago(ABC):
    @abstractmethod
    def consultar_saldo(self) -> float:
        pass

    @abstractmethod
    def pagar(self, monto: float) -> bool:
        pass


class TarjetaCredito(SistemaPago):
    def __init__(self, numero: str, saldo: float):
        self.__numero = numero
        self.__saldo = saldo

    def consultar_saldo(self) -> float:
        return self.__saldo

    def pagar(self, monto: float) -> bool:
        if monto <= self.__saldo:
            self.__saldo -= monto
            return True
        return False


class Contrato(SistemaPago):
    def __init__(self, numero: str, limite: float):
        self.__numero = numero
        self.__limite = limite

    def consultar_saldo(self) -> float:
        return self.__limite

    def pagar(self, monto: float) -> bool:
        if monto <= self.__limite:
            self.__limite -= monto
            return True
        return False


# ══════════════════════════════════════
# PRODUCTO
# ══════════════════════════════════════
class Producto:
    def __init__(self, nombre: str, precio: float):
        self.nombre = nombre
        self.precio = precio

    def __str__(self):
        return f"{self.nombre} (${self.precio:.2f})"


# ══════════════════════════════════════
# PEDIDO con COMPOSICIÓN de detalles
# ══════════════════════════════════════
class DetallePedido:
    def __init__(self, producto: Producto, cantidad: int):
        self.producto = producto
        self.cantidad = cantidad

    @property
    def subtotal(self) -> float:
        return self.producto.precio * self.cantidad

    def __str__(self):
        return f"  {self.producto.nombre} x{self.cantidad} = ${self.subtotal:.2f}"


class Pedido:
    def __init__(self, numero: str, fecha: str):
        self.numero = numero
        self.fecha = fecha
        self.__detalles = []   # COMPOSICIÓN: los detalles pertenecen al pedido

    def agregar(self, producto: Producto, cantidad: int):
        self.__detalles.append(DetallePedido(producto, cantidad))

    @property
    def total(self) -> float:
        return sum(d.subtotal for d in self.__detalles)

    def __str__(self):
        lineas = [f"Pedido #{self.numero} ({self.fecha})"]
        for d in self.__detalles:
            lineas.append(str(d))
        lineas.append(f"  TOTAL: ${self.total:.2f}")
        return "\n".join(lineas)


# ══════════════════════════════════════
# CLIENTES (Herencia)
# ══════════════════════════════════════
class Cliente(ABC):
    def __init__(self, nombre: str, direccion: str):
        self.nombre = nombre
        self.direccion = direccion
        self._pedidos = []

    def agregar_pedido(self, pedido: Pedido):
        self._pedidos.append(pedido)


class ClientePersonal(Cliente):
    def __init__(self, nombre: str, direccion: str, tarjeta: TarjetaCredito):
        super().__init__(nombre, direccion)
        self.tarjeta = tarjeta


class ClienteCorporativo(Cliente):
    def __init__(self, nombre: str, direccion: str, contrato: Contrato):
        super().__init__(nombre, direccion)
        self.contrato = contrato
        self.vendedor = None


# ══════════════════════════════════════
# VENDEDOR (Asociación reflexiva)
# ══════════════════════════════════════
class Vendedor:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.clientes = []
        self.jefe = None
        self.subordinados = []

    def asignar_cliente(self, cliente: ClienteCorporativo):
        self.clientes.append(cliente)
        cliente.vendedor = self

    def asignar_subordinado(self, vendedor):
        self.subordinados.append(vendedor)
        vendedor.jefe = self


# ══════════════════════════════════════
# PROGRAMA DE PRUEBA
# ══════════════════════════════════════
# Productos
laptop = Producto("Laptop HP", 899.99)
mouse = Producto("Mouse Logitech", 25.50)
teclado = Producto("Teclado Mecánico", 75.00)

# Cliente personal con tarjeta
tarjeta = TarjetaCredito("4532-XXXX-XXXX-1234", 5000.00)
ana = ClientePersonal("Ana García", "Av. Principal 123", tarjeta)

# Pedido de Ana (composición: los detalles pertenecen al pedido)
pedido1 = Pedido("001", "2026-04-13")
pedido1.agregar(laptop, 1)
pedido1.agregar(mouse, 2)
ana.agregar_pedido(pedido1)

# Cliente corporativo con contrato
contrato = Contrato("CORP-2026-001", 50000.00)
techcorp = ClienteCorporativo("TechCorp S.A.", "Zona Industrial km 5", contrato)

# Vendedores con asociación reflexiva
jefe = Vendedor("Carlos Mendoza")
vendedor1 = Vendedor("María López")
jefe.asignar_subordinado(vendedor1)
vendedor1.asignar_cliente(techcorp)

# Resultados
print(pedido1)
print(f"\nSaldo tarjeta Ana: ${ana.tarjeta.consultar_saldo():.2f}")
print(f"Vendedor de TechCorp: {techcorp.vendedor.nombre}")
print(f"Jefe de {vendedor1.nombre}: {vendedor1.jefe.nombre}")
```

**Salida:**
```
Pedido #001 (2026-04-13)
  Laptop HP x1 = $899.99
  Mouse Logitech x2 = $51.00
  TOTAL: $950.99

Saldo tarjeta Ana: $5000.00
Vendedor de TechCorp: María López
Jefe de María López: Carlos Mendoza
```

### 💡 ¿Se da cuenta de lo que acaba de pasar?

Pasamos de un **texto en español** (los requisitos) a un **diagrama visual** y luego a **código funcional en Python**. Ese es el poder de UML: **transformar ideas en software de forma ordenada**.

---

## 6. Errores comunes al diagramar

| ❌ Error | ✅ Correcto | 💡 Pregunta que lo resuelve |
|----------|------------|---------------------------|
| Usar herencia para "tiene un" | Motor no **es un** Auto. Motor es **parte de** Auto → composición | "¿X es un tipo de Y?" |
| Olvidar la cardinalidad | Siempre indique cuántos objetos participan en cada extremo | "¿Cuántos A tiene cada B?" |
| Confundir agregación y composición | Pregúntese: "¿la parte puede existir sin el todo?" | "Si destruyo el todo, ¿la parte sobrevive?" |
| Poner demasiados detalles | El diagrama muestra la **estructura**, no la implementación | "¿Esto es diseño o implementación?" |
| No poner visibilidad | Siempre indique `+`, `-`, `#` en atributos y métodos | "¿Quién debería poder acceder a esto?" |

---

## Método de los 5 pasos — Su herramienta para cualquier problema

```
1. LEER los requisitos subrayando sustantivos (→ clases) y verbos (→ métodos)
2. LISTAR las clases candidatas y descartar las que no son entidades
3. DEFINIR atributos y métodos de cada clase
4. IDENTIFICAR relaciones, su tipo y cardinalidad
5. DIBUJAR el diagrama completo con visibilidades
```

> **Este método funciona para CUALQUIER sistema**, desde un ejercicio de examen hasta un proyecto real. Memorícelo.

---

## Actividad de cierre

### Ejercicio completo (equipos de 3, 25 min)

Aplique los **5 pasos** al siguiente enunciado:

> *"Una **biblioteca** tiene **libros** y **revistas**. Los **socios** pueden realizar **préstamos** de uno o más **ejemplares**. Cada préstamo registra la fecha de salida y la de devolución. Los **empleados** gestionan los préstamos y pueden ser **bibliotecarios** o **administradores**. Los administradores tienen un nivel de acceso al sistema."*

**Entregable:**
1. Lista de clases con atributos y métodos
2. Tabla de relaciones con tipo y cardinalidad
3. Diagrama de clases completo con visibilidades

### Para pensar antes de irse

> ¿Libro y Revista deberían **heredar** de una clase en común? ¿De cuál? ¿Qué atributos compartirían y cuáles serían propios de cada una?

---

## Lo que hemos construido en 4 semanas

```
Semana 1: ¿QUÉ es la POO?       → Entendimos el paradigma y los 4 pilares
Semana 2: ¿CÓMO se escribe?     → Construimos clases reales en Python
Semana 3: ¿CÓMO se muestra?     → Creamos interfaces web con HTML/CSS
Semana 4: ¿CÓMO se diseña?      → Aprendimos a planificar con UML

→ Ahora tienen las herramientas para PENSAR, DISEÑAR, CONSTRUIR y MOSTRAR un sistema completo.
```

---

## Bibliografía

- Booch, G.; Rumbaugh, J.; Jacobson, I. (2005). *The Unified Modeling Language User Guide*. 2nd ed. Addison-Wesley.
- Schach, S. (2006). *Ingeniería de Software Clásica y Orientada a Objetos*. McGraw-Hill.
- Lass Orellana, C. (2005). *Programación Orientada a Objetos*. Universidad de Milagro.
- Fowler, M. (2003). *UML Distilled*. 3rd ed. Addison-Wesley.
