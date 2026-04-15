# 📚 Caso de Estudio 01: Sistema de Gestión de Biblioteca Universitaria

## Información General

| Campo | Detalle |
|-------|---------|
| **Asignatura** | Programación Orientada a Objetos |
| **Duración** | 2 horas (práctica guiada) |
| **Nivel** | Básico |
| **Herramientas** | Python 3.10+, editor de texto/IDE, papel y lápiz |
| **Prerrequisitos** | Conceptos básicos de POO (clases, objetos, herencia), sintaxis básica de Python |

## Objetivo de Aprendizaje

Al finalizar esta práctica, el estudiante será capaz de:

1. **Extraer requerimientos** a partir de una narrativa del mundo real.
2. **Aplicar el proceso de abstracción** para identificar entidades, atributos y comportamientos relevantes.
3. **Diseñar un diagrama de clases UML** con relaciones, visibilidad y cardinalidad.
4. **Transcribir el diseño UML a código Python** funcional y ejecutable.

## Distribución del Tiempo

| Fase | Actividad | Duración |
|------|-----------|----------|
| **Fase 1** | Requerimientos — Entender el problema | 30 min |
| **Fase 2** | Análisis — Proceso de abstracción | 20 min |
| **Fase 3** | Diseño — Diagrama de clases UML | 30 min |
| **Fase 4** | Desarrollo — Codificación en Python | 40 min |

---

# FASE 1: REQUERIMIENTOS

## ⏱️ Duración: 30 minutos

### 1.1 Narrativa del Problema

Lee con atención el siguiente escenario:

> La **Biblioteca Central de la UNEMI** necesita un sistema básico para gestionar el préstamo de libros a estudiantes. Actualmente, todo se realiza de forma manual en cuadernos y hojas de registro, lo que provoca pérdida de información, préstamos duplicados y libros extraviados.
>
> El sistema debe permitir **registrar libros** con su título, autor, número ISBN y estado de disponibilidad. También debe permitir **registrar estudiantes** con su cédula, nombre, apellido y carrera universitaria.
>
> Cuando un estudiante solicita un libro, se genera un **préstamo** que registra la fecha del préstamo, la fecha límite de devolución y el estado del préstamo (activo o devuelto). Un estudiante puede tener **varios préstamos activos**, pero un libro solo puede estar prestado a **un estudiante a la vez**.
>
> La biblioteca necesita poder **consultar los préstamos activos** de un estudiante, **registrar la devolución** de un libro y **verificar la disponibilidad** de un libro antes de prestarlo.

---

### 1.2 Ejercicio Guiado: Identificación de Sustantivos y Verbos

Vamos a aplicar el **Método de los 5 Pasos** para analizar los requerimientos.

#### Paso 1 — Subrayar sustantivos y verbos clave

**Instrucción**: Vuelve a leer la narrativa. Con un color, subraya los **sustantivos** (posibles clases/atributos). Con otro color, subraya los **verbos** (posibles métodos).

> 💡 **Tip**: No todos los sustantivos serán clases. Algunos serán atributos de una clase. Pregúntate: *¿Este sustantivo tiene características propias y comportamientos? Si sí → posible clase. Si no → posible atributo.*

#### ✍️ Hazlo tú primero

Antes de continuar, toma **5 minutos** para hacer este ejercicio en papel. Anota:
- Los sustantivos que encontraste
- Los verbos que encontraste
- Cuáles crees que son clases y cuáles atributos

---

#### Solución: Sustantivos identificados

| Sustantivo | ¿Clase o Atributo? | Justificación |
|-----------|---------------------|---------------|
| Biblioteca | **Clase** | Tiene comportamientos propios (gestionar libros, préstamos) |
| Libro | **Clase** | Tiene múltiples atributos y comportamientos propios |
| Estudiante | **Clase** | Tiene datos personales y relación con préstamos |
| Préstamo | **Clase** | Conecta un estudiante con un libro, tiene datos propios |
| Título | Atributo | Característica de un Libro |
| Autor | Atributo | Característica de un Libro |
| ISBN | Atributo | Identificador de un Libro |
| Disponibilidad | Atributo | Estado de un Libro |
| Cédula | Atributo | Identificador de un Estudiante |
| Nombre | Atributo | Característica de una persona |
| Apellido | Atributo | Característica de una persona |
| Carrera | Atributo | Característica de un Estudiante |
| Fecha de préstamo | Atributo | Dato del Préstamo |
| Fecha de devolución | Atributo | Dato del Préstamo |
| Estado del préstamo | Atributo | Dato del Préstamo |

#### Solución: Verbos identificados

| Verbo | Posible Método | ¿De qué clase? |
|-------|---------------|-----------------|
| Registrar libros | `registrar_libro()` | Biblioteca |
| Registrar estudiantes | `registrar_estudiante()` | Biblioteca |
| Solicitar un libro (prestar) | `prestar_libro()` | Biblioteca |
| Consultar préstamos activos | `consultar_prestamos()` | Biblioteca |
| Registrar devolución | `devolver_libro()` | Biblioteca / Préstamo |
| Verificar disponibilidad | `esta_disponible()` | Libro |

---

### 1.3 Lista de Requerimientos Funcionales

A partir del análisis anterior, formalizamos los requerimientos:

| ID | Requerimiento | Prioridad |
|----|--------------|-----------|
| RF-01 | El sistema debe permitir registrar libros con título, autor, ISBN y disponibilidad | Alta |
| RF-02 | El sistema debe permitir registrar estudiantes con cédula, nombre, apellido y carrera | Alta |
| RF-03 | El sistema debe permitir registrar un préstamo asociando un estudiante con un libro | Alta |
| RF-04 | El sistema debe validar que un libro esté disponible antes de prestarlo | Alta |
| RF-05 | El sistema debe permitir registrar la devolución de un libro | Alta |
| RF-06 | El sistema debe permitir consultar los préstamos activos de un estudiante | Media |

---

### 🤔 Pausa para Pensar

> ¿Notaste que "Estudiante" tiene atributos como cédula, nombre y apellido que podrían pertenecer a cualquier persona? ¿Qué concepto de POO nos permite separar los datos generales de persona de los datos específicos de estudiante?
>
> **Respuesta**: ¡La **herencia**! Podemos crear una clase `Persona` con los datos generales, y `Estudiante` que herede de ella y agregue el atributo `carrera`.

---

# FASE 2: ANÁLISIS — PROCESO DE ABSTRACCIÓN

## ⏱️ Duración: 20 minutos

### 2.1 ¿Qué es Abstraer?

Abstraer es el proceso de **seleccionar solo las características relevantes** de un objeto del mundo real para representarlo en nuestro sistema. No necesitamos modelar TODO — solo lo que el sistema necesita.

**Analogía**: Cuando completas una ficha de inscripción en la universidad, no te piden tu color de ojos ni tu comida favorita. Solo los datos **relevantes** para el proceso académico. Eso es abstracción.

### 2.2 Paso a Paso: Abstracción de Entidades

Vamos a abstraer cada entidad identificada en la Fase 1.

#### ✍️ Hazlo tú primero

Antes de ver la solución, completa esta tabla por tu cuenta para **cada entidad** (Persona, Estudiante, Libro, Préstamo, Biblioteca):

| Entidad | Atributos Esenciales | Comportamientos | ¿Qué descarto del mundo real? |
|---------|---------------------|-----------------|-------------------------------|
| ¿...?   | ¿...?               | ¿...?           | ¿...?                         |

Tómate **10 minutos** para completarla.

---

#### Solución: Tabla de Abstracción Completa

**Entidad 1: Persona** (clase base)

| Aspecto | Detalle |
|---------|---------|
| **Atributos esenciales** | cédula, nombre, apellido |
| **Comportamientos** | Mostrar información personal (`__str__`) |
| **¿Qué descarto?** | Dirección, teléfono, fecha de nacimiento, foto — no son necesarios para el sistema de biblioteca |

**Entidad 2: Estudiante** (hereda de Persona)

| Aspecto | Detalle |
|---------|---------|
| **Atributos esenciales** | carrera (hereda: cédula, nombre, apellido) |
| **Comportamientos** | Mostrar información completa incluyendo carrera |
| **¿Qué descarto?** | Semestre, promedio, materias inscritas — no son relevantes para préstamos |

**Entidad 3: Libro**

| Aspecto | Detalle |
|---------|---------|
| **Atributos esenciales** | isbn, titulo, autor, disponible (bool) |
| **Comportamientos** | Verificar disponibilidad, marcar como prestado, marcar como devuelto, mostrar información |
| **¿Qué descarto?** | Número de páginas, editorial, año de publicación, ubicación en estante — no son necesarios para el préstamo |

**Entidad 4: Préstamo**

| Aspecto | Detalle |
|---------|---------|
| **Atributos esenciales** | libro, estudiante, fecha_prestamo, fecha_devolucion, activo (bool) |
| **Comportamientos** | Registrar devolución, mostrar información del préstamo |
| **¿Qué descarto?** | Multas, renovaciones, observaciones — complejidad que no necesitamos en este caso básico |

**Entidad 5: Biblioteca**

| Aspecto | Detalle |
|---------|---------|
| **Atributos esenciales** | nombre, lista de libros, lista de estudiantes, lista de préstamos |
| **Comportamientos** | Registrar libro, registrar estudiante, prestar libro, devolver libro, consultar préstamos activos |
| **¿Qué descarto?** | Horarios, ubicación física, personal administrativo — fuera del alcance |

---

### 2.3 Identificación de Relaciones

Ahora identifiquemos cómo se relacionan las entidades entre sí:

| Relación | Tipo | Justificación |
|----------|------|---------------|
| `Estudiante` **es un** `Persona` | **Herencia** | Un estudiante es un tipo especial de persona con atributo adicional (carrera) |
| `Préstamo` **contiene un** `Libro` | **Asociación** | Un préstamo referencia a un libro, pero el libro existe independientemente del préstamo |
| `Préstamo` **contiene un** `Estudiante` | **Asociación** | Un préstamo referencia a un estudiante, pero el estudiante existe independientemente |
| `Biblioteca` **tiene muchos** `Libro` | **Composición** | La biblioteca gestiona sus libros; si la biblioteca se elimina, sus registros de libros también |
| `Biblioteca` **tiene muchos** `Estudiante` | **Agregación** | La biblioteca registra estudiantes, pero los estudiantes existen fuera de la biblioteca |
| `Biblioteca` **tiene muchos** `Préstamo` | **Composición** | Los préstamos son gestionados por la biblioteca |

### 🤔 Pausa para Pensar

> ¿Por qué la relación entre `Biblioteca` y `Libro` es **composición**, pero la relación entre `Biblioteca` y `Estudiante` es **agregación**?
>
> **Pista**: Pregúntate: *¿La parte puede existir sin el todo?*
> - Si la biblioteca cierra, ¿los registros de libros de ESA biblioteca tienen sentido solos? → **No** → Composición (◆)
> - Si la biblioteca cierra, ¿los estudiantes dejan de existir? → **No, siguen siendo estudiantes** → Agregación (◇)

---

# FASE 3: DISEÑO — DIAGRAMA DE CLASES UML

## ⏱️ Duración: 30 minutos

### 3.1 Recordatorio: Elementos del Diagrama de Clases

Cada clase se representa como un **rectángulo dividido en 3 secciones**:

```
┌──────────────────────┐
│    NombreClase        │  ← Nombre
├──────────────────────┤
│ - atributo: tipo      │  ← Atributos
├──────────────────────┤
│ + metodo(): retorno   │  ← Métodos
└──────────────────────┘
```

**Modificadores de visibilidad**:
- `+` público — accesible desde cualquier lugar
- `-` privado — solo accesible dentro de la clase
- `#` protegido — accesible en la clase y sus hijas

**Relaciones clave**:
- `────▷` Herencia (generalización): "es un tipo de"
- `◆──────` Composición: "contiene y no existe sin el todo"
- `◇──────` Agregación: "tiene, pero las partes son independientes"

---

### 3.2 Construcción Paso a Paso del Diagrama

#### Paso 1 — Definir cada clase individualmente

#### ✍️ Hazlo tú primero

Dibuja en papel cada clase como un rectángulo con sus 3 secciones. Usa la tabla de abstracción de la Fase 2. Tómate **5 minutos**.

---

#### Solución: Clases individuales

**Clase `Persona`** (clase base):
```
┌──────────────────────────────┐
│          Persona              │
├──────────────────────────────┤
│ - _cedula: str                │
│ - _nombre: str                │
│ - _apellido: str              │
├──────────────────────────────┤
│ + cedula: str  {property}     │
│ + nombre: str  {property}     │
│ + apellido: str  {property}   │
│ + __str__(): str              │
└──────────────────────────────┘
```

**Clase `Estudiante`** (hereda de Persona):
```
┌──────────────────────────────┐
│         Estudiante            │
├──────────────────────────────┤
│ - _carrera: str               │
├──────────────────────────────┤
│ + carrera: str  {property}    │
│ + __str__(): str              │
└──────────────────────────────┘
```

**Clase `Libro`**:
```
┌──────────────────────────────────┐
│             Libro                 │
├──────────────────────────────────┤
│ - _isbn: str                      │
│ - _titulo: str                    │
│ - _autor: str                     │
│ - _disponible: bool               │
├──────────────────────────────────┤
│ + isbn: str  {property}           │
│ + titulo: str  {property}         │
│ + autor: str  {property}          │
│ + disponible: bool  {property}    │
│ + prestar(): None                 │
│ + devolver(): None                │
│ + __str__(): str                  │
└──────────────────────────────────┘
```

**Clase `Prestamo`**:
```
┌────────────────────────────────────────┐
│              Prestamo                   │
├────────────────────────────────────────┤
│ - _libro: Libro                         │
│ - _estudiante: Estudiante               │
│ - _fecha_prestamo: str                  │
│ - _fecha_devolucion: str                │
│ - _activo: bool                         │
├────────────────────────────────────────┤
│ + libro: Libro  {property}              │
│ + estudiante: Estudiante  {property}    │
│ + activo: bool  {property}              │
│ + registrar_devolucion(): None          │
│ + __str__(): str                        │
└────────────────────────────────────────┘
```

**Clase `Biblioteca`**:
```
┌─────────────────────────────────────────────────────────┐
│                      Biblioteca                          │
├─────────────────────────────────────────────────────────┤
│ - _nombre: str                                           │
│ - _libros: list[Libro]                                   │
│ - _estudiantes: list[Estudiante]                         │
│ - _prestamos: list[Prestamo]                             │
├─────────────────────────────────────────────────────────┤
│ + registrar_libro(libro: Libro): None                    │
│ + registrar_estudiante(estudiante: Estudiante): None     │
│ + prestar_libro(isbn: str, cedula: str, fecha: str,      │
│                 fecha_dev: str): str                      │
│ + devolver_libro(isbn: str, cedula: str): str            │
│ + consultar_prestamos_activos(cedula: str): list         │
│ + __str__(): str                                         │
└─────────────────────────────────────────────────────────┘
```

---

#### Paso 2 — Agregar relaciones y cardinalidad

Ahora conecta las clases con las relaciones identificadas en la Fase 2:

```
                    ┌──────────┐
                    │ Persona  │
                    └────▲─────┘
                         │  (herencia)
                         │
                    ┌────┴─────┐
              ┌─────│Estudiante│─────┐
              │     └──────────┘     │
              │                      │
         0..* │                      │ 0..*
              │                      │
    ┌─────────┴──┐           ┌───────┴────┐
    │ Biblioteca  │◆─────────│  Prestamo   │
    └─────────┬──┘   0..*   └───────┬────┘
              │                     │
         1..* │                     │ 1
              │                     │
         ┌────┴─────┐              │
         │   Libro   │◄────────────┘
         └──────────┘
```

**Cardinalidades**:
- Una `Biblioteca` tiene `1..*` libros (al menos uno)
- Una `Biblioteca` tiene `0..*` estudiantes registrados
- Una `Biblioteca` tiene `0..*` préstamos
- Un `Préstamo` tiene exactamente `1` libro y `1` estudiante

---

#### Paso 3 — Diagrama completo en PlantUML

```plantuml
@startuml Diagrama_Clases_Biblioteca

skinparam classAttributeIconSize 0
skinparam classFontSize 14
skinparam classFontStyle bold

class Persona {
    - _cedula: str
    - _nombre: str
    - _apellido: str
    + cedula: str <<property>>
    + nombre: str <<property>>
    + apellido: str <<property>>
    + __str__(): str
}

class Estudiante {
    - _carrera: str
    + carrera: str <<property>>
    + __str__(): str
}

class Libro {
    - _isbn: str
    - _titulo: str
    - _autor: str
    - _disponible: bool
    + isbn: str <<property>>
    + titulo: str <<property>>
    + autor: str <<property>>
    + disponible: bool <<property>>
    + prestar(): None
    + devolver(): None
    + __str__(): str
}

class Prestamo {
    - _libro: Libro
    - _estudiante: Estudiante
    - _fecha_prestamo: str
    - _fecha_devolucion: str
    - _activo: bool
    + libro: Libro <<property>>
    + estudiante: Estudiante <<property>>
    + activo: bool <<property>>
    + registrar_devolucion(): None
    + __str__(): str
}

class Biblioteca {
    - _nombre: str
    - _libros: list
    - _estudiantes: list
    - _prestamos: list
    + registrar_libro(libro: Libro): None
    + registrar_estudiante(est: Estudiante): None
    + prestar_libro(isbn, cedula, fecha, fecha_dev): str
    + devolver_libro(isbn, cedula): str
    + consultar_prestamos_activos(cedula): list
    + __str__(): str
}

Estudiante --|> Persona : hereda
Biblioteca "1" *-- "1..*" Libro : contiene
Biblioteca "1" o-- "0..*" Estudiante : registra
Biblioteca "1" *-- "0..*" Prestamo : gestiona
Prestamo "0..*" --> "1" Libro : referencia
Prestamo "0..*" --> "1" Estudiante : referencia

@enduml
```

> 💡 **Nota**: Puedes copiar este código en [PlantUML Online](https://www.plantuml.com/plantuml/uml/) para visualizar el diagrama gráficamente.

### 🤔 Pausa para Pensar

> Observa el diagrama completo. ¿Puedes identificar los **4 pilares de la POO** en acción?
>
> - **Abstracción**: Cada clase modela solo los atributos relevantes para el sistema.
> - **Encapsulamiento**: Los atributos son privados (`-`), accesibles solo mediante propiedades (`+`).
> - **Herencia**: `Estudiante` hereda de `Persona` y reutiliza sus atributos.
> - **Polimorfismo**: El método `__str__()` se redefine en `Estudiante` para mostrar información adicional.

---

# FASE 4: DESARROLLO — CODIFICACIÓN EN PYTHON

## ⏱️ Duración: 40 minutos

### 4.1 Reglas de Transcripción: UML → Python

Antes de codificar, estas son las reglas para convertir el diagrama UML a código Python:

| UML | Python |
|-----|--------|
| Nombre de clase | `class NombreClase:` |
| Atributo privado `-_atributo` | `self._atributo` en `__init__` |
| Método público `+ metodo()` | `def metodo(self):` |
| Propiedad `<<property>>` | Decorador `@property` |
| Herencia `Hijo ──▷ Padre` | `class Hijo(Padre):` |
| Constructor | `def __init__(self, ...):` |
| Herencia en constructor | `super().__init__(...)` |

---

### 4.2 Estructura de Archivos a Crear

Crea la siguiente estructura de carpetas y archivos:

```
mi_biblioteca/
├── modelo/
│   ├── persona.py
│   ├── estudiante.py
│   ├── libro.py
│   ├── prestamo.py
│   └── biblioteca.py
└── main.py
```

---

### 4.3 Transcripción Clase por Clase

#### Clase 1: `persona.py` — La clase base

Observa el UML de `Persona` y transcríbelo:

```
UML:                                    Python:
─────────────────                       ─────────────────
- _cedula: str         →               self._cedula
- _nombre: str         →               self._nombre
- _apellido: str       →               self._apellido
+ cedula <<property>>  →               @property + def cedula(self)
+ __str__(): str       →               def __str__(self)
```

#### ✍️ Hazlo tú primero

Intenta escribir el código de la clase `Persona` antes de ver la solución. Recuerda:
- Usar `self._atributo` para atributos privados
- Usar `@property` para las propiedades
- Implementar `__str__` para representación legible

---

#### Solución:

```python
# modelo/persona.py

class Persona:
    """Clase base que representa a una persona."""

    def __init__(self, cedula: str, nombre: str, apellido: str):
        self._cedula = cedula
        self._nombre = nombre
        self._apellido = apellido

    @property
    def cedula(self) -> str:
        return self._cedula

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def apellido(self) -> str:
        return self._apellido

    def __str__(self) -> str:
        return f"{self._cedula}: {self._nombre} {self._apellido}"
```

**Explicación línea por línea:**
- `class Persona:` → Define la clase (del rectángulo superior del UML).
- `def __init__(self, ...)` → Constructor que inicializa los atributos privados.
- `self._cedula` → El guion bajo `_` indica atributo privado (convención Python = `-` en UML).
- `@property` → Permite acceder al atributo como si fuera público: `persona.cedula` en vez de `persona.get_cedula()`.
- `__str__` → Método especial para representación legible del objeto.

---

#### Clase 2: `estudiante.py` — Herencia en acción

```python
# modelo/estudiante.py

from modelo.persona import Persona


class Estudiante(Persona):
    """Estudiante universitario. Hereda de Persona."""

    def __init__(self, cedula: str, nombre: str, apellido: str, carrera: str):
        super().__init__(cedula, nombre, apellido)
        self._carrera = carrera

    @property
    def carrera(self) -> str:
        return self._carrera

    def __str__(self) -> str:
        return f"{super().__str__()} | Carrera: {self._carrera}"
```

**Puntos clave:**
- `class Estudiante(Persona)` → La herencia del UML (`Estudiante ──▷ Persona`).
- `super().__init__(...)` → Llama al constructor de `Persona` para inicializar cédula, nombre y apellido. **No duplicamos código**.
- `super().__str__()` → Reutiliza la representación de `Persona` y le agrega la carrera.

---

#### Clase 3: `libro.py` — Encapsulamiento con lógica

```python
# modelo/libro.py

class Libro:
    """Representa un libro de la biblioteca."""

    def __init__(self, isbn: str, titulo: str, autor: str):
        self._isbn = isbn
        self._titulo = titulo
        self._autor = autor
        self._disponible = True  # Por defecto, un libro nuevo está disponible

    @property
    def isbn(self) -> str:
        return self._isbn

    @property
    def titulo(self) -> str:
        return self._titulo

    @property
    def autor(self) -> str:
        return self._autor

    @property
    def disponible(self) -> bool:
        return self._disponible

    def prestar(self) -> None:
        """Marca el libro como no disponible."""
        self._disponible = False

    def devolver(self) -> None:
        """Marca el libro como disponible."""
        self._disponible = True

    def __str__(self) -> str:
        estado = "Disponible" if self._disponible else "Prestado"
        return f"[{self._isbn}] {self._titulo} - {self._autor} ({estado})"
```

**Puntos clave:**
- `_disponible = True` → Valor por defecto, no se pide en el constructor.
- `prestar()` y `devolver()` → Métodos que **controlan el acceso** al estado interno. El código externo no puede hacer `libro._disponible = False` directamente. Esto es **encapsulamiento**.

---

#### Clase 4: `prestamo.py` — Asociación entre clases

```python
# modelo/prestamo.py

from modelo.libro import Libro
from modelo.estudiante import Estudiante


class Prestamo:
    """Representa un préstamo de un libro a un estudiante."""

    def __init__(self, libro: Libro, estudiante: Estudiante,
                 fecha_prestamo: str, fecha_devolucion: str):
        self._libro = libro
        self._estudiante = estudiante
        self._fecha_prestamo = fecha_prestamo
        self._fecha_devolucion = fecha_devolucion
        self._activo = True

    @property
    def libro(self) -> Libro:
        return self._libro

    @property
    def estudiante(self) -> Estudiante:
        return self._estudiante

    @property
    def activo(self) -> bool:
        return self._activo

    def registrar_devolucion(self) -> None:
        """Marca el préstamo como devuelto y libera el libro."""
        self._activo = False
        self._libro.devolver()

    def __str__(self) -> str:
        estado = "ACTIVO" if self._activo else "DEVUELTO"
        return (f"Préstamo [{estado}]: {self._libro.titulo} → "
                f"{self._estudiante.nombre} {self._estudiante.apellido} | "
                f"Desde: {self._fecha_prestamo} | "
                f"Hasta: {self._fecha_devolucion}")
```

**Puntos clave:**
- `self._libro = libro` → Esto es la **asociación** del UML. `Prestamo` no crea el libro, solo lo **referencia**.
- `registrar_devolucion()` → Muestra cómo los objetos **colaboran**: el préstamo le dice al libro que se devuelva (`self._libro.devolver()`).

---

#### Clase 5: `biblioteca.py` — La clase gestora

```python
# modelo/biblioteca.py

from modelo.libro import Libro
from modelo.estudiante import Estudiante
from modelo.prestamo import Prestamo


class Biblioteca:
    """Gestiona libros, estudiantes y préstamos."""

    def __init__(self, nombre: str):
        self._nombre = nombre
        self._libros = []
        self._estudiantes = []
        self._prestamos = []

    def registrar_libro(self, libro: Libro) -> None:
        """Agrega un libro al catálogo de la biblioteca."""
        self._libros.append(libro)
        print(f"  ✓ Libro registrado: {libro.titulo}")

    def registrar_estudiante(self, estudiante: Estudiante) -> None:
        """Registra un estudiante en la biblioteca."""
        self._estudiantes.append(estudiante)
        print(f"  ✓ Estudiante registrado: {estudiante.nombre} {estudiante.apellido}")

    def _buscar_libro(self, isbn: str) -> Libro:
        """Busca un libro por ISBN. Retorna None si no existe."""
        for libro in self._libros:
            if libro.isbn == isbn:
                return libro
        return None

    def _buscar_estudiante(self, cedula: str) -> Estudiante:
        """Busca un estudiante por cédula. Retorna None si no existe."""
        for estudiante in self._estudiantes:
            if estudiante.cedula == cedula:
                return estudiante
        return None

    def prestar_libro(self, isbn: str, cedula: str,
                      fecha_prestamo: str, fecha_devolucion: str) -> str:
        """Registra un préstamo si el libro está disponible."""
        libro = self._buscar_libro(isbn)
        if libro is None:
            return f"  ✗ Error: No se encontró el libro con ISBN {isbn}"

        estudiante = self._buscar_estudiante(cedula)
        if estudiante is None:
            return f"  ✗ Error: No se encontró el estudiante con cédula {cedula}"

        if not libro.disponible:
            return f"  ✗ Error: El libro '{libro.titulo}' no está disponible"

        libro.prestar()
        prestamo = Prestamo(libro, estudiante, fecha_prestamo, fecha_devolucion)
        self._prestamos.append(prestamo)
        return f"  ✓ Préstamo registrado: '{libro.titulo}' → {estudiante.nombre}"

    def devolver_libro(self, isbn: str, cedula: str) -> str:
        """Registra la devolución de un libro."""
        for prestamo in self._prestamos:
            if (prestamo.libro.isbn == isbn and
                prestamo.estudiante.cedula == cedula and
                prestamo.activo):
                prestamo.registrar_devolucion()
                return f"  ✓ Devolución registrada: '{prestamo.libro.titulo}'"

        return "  ✗ Error: No se encontró un préstamo activo con esos datos"

    def consultar_prestamos_activos(self, cedula: str) -> list:
        """Retorna los préstamos activos de un estudiante."""
        activos = []
        for prestamo in self._prestamos:
            if prestamo.estudiante.cedula == cedula and prestamo.activo:
                activos.append(prestamo)
        return activos

    def __str__(self) -> str:
        return (f"Biblioteca '{self._nombre}' | "
                f"Libros: {len(self._libros)} | "
                f"Estudiantes: {len(self._estudiantes)} | "
                f"Préstamos: {len(self._prestamos)}")
```

**Puntos clave:**
- `_buscar_libro()` y `_buscar_estudiante()` son métodos **privados** (prefijo `_`). Solo la biblioteca los usa internamente.
- `prestar_libro()` **valida** antes de actuar: verifica que el libro exista, que el estudiante exista, y que el libro esté disponible. Esto corresponde al **RF-04**.
- Las listas `_libros`, `_estudiantes`, `_prestamos` representan la **composición/agregación** del UML.

---

### 4.4 Programa Principal — Uniendo Todo

```python
# main.py

from modelo.libro import Libro
from modelo.estudiante import Estudiante
from modelo.biblioteca import Biblioteca


def main():
    # ─── Crear la biblioteca ───
    print("=" * 60)
    print("  SISTEMA DE GESTIÓN DE BIBLIOTECA UNEMI")
    print("=" * 60)

    biblioteca = Biblioteca("Biblioteca Central UNEMI")
    print(f"\n{biblioteca}\n")

    # ─── Registrar libros (RF-01) ───
    print("── Registrando libros ──")
    libro1 = Libro("978-0-13-468599-1", "El Principito", "Antoine de Saint-Exupéry")
    libro2 = Libro("978-0-06-112008-4", "Cien Años de Soledad", "Gabriel García Márquez")
    libro3 = Libro("978-84-376-0494-7", "Don Quijote de la Mancha", "Miguel de Cervantes")

    biblioteca.registrar_libro(libro1)
    biblioteca.registrar_libro(libro2)
    biblioteca.registrar_libro(libro3)

    # ─── Registrar estudiantes (RF-02) ───
    print("\n── Registrando estudiantes ──")
    est1 = Estudiante("0926400615", "María", "López", "Ingeniería en Sistemas")
    est2 = Estudiante("0912345678", "Carlos", "Ramírez", "Ingeniería Industrial")

    biblioteca.registrar_estudiante(est1)
    biblioteca.registrar_estudiante(est2)

    # ─── Estado actual ───
    print(f"\n{biblioteca}\n")

    # ─── Realizar préstamos (RF-03 y RF-04) ───
    print("── Realizando préstamos ──")
    resultado = biblioteca.prestar_libro(
        "978-0-13-468599-1", "0926400615", "2026-04-15", "2026-04-29"
    )
    print(resultado)

    resultado = biblioteca.prestar_libro(
        "978-0-06-112008-4", "0926400615", "2026-04-15", "2026-05-01"
    )
    print(resultado)

    resultado = biblioteca.prestar_libro(
        "978-84-376-0494-7", "0912345678", "2026-04-15", "2026-04-22"
    )
    print(resultado)

    # ─── Intentar prestar un libro ya prestado (RF-04: validación) ───
    print("\n── Intentando prestar libro ya prestado ──")
    resultado = biblioteca.prestar_libro(
        "978-0-13-468599-1", "0912345678", "2026-04-16", "2026-04-30"
    )
    print(resultado)

    # ─── Consultar préstamos activos (RF-06) ───
    print("\n── Préstamos activos de María López ──")
    prestamos_maria = biblioteca.consultar_prestamos_activos("0926400615")
    for prestamo in prestamos_maria:
        print(f"  → {prestamo}")

    # ─── Devolver un libro (RF-05) ───
    print("\n── Devolviendo un libro ──")
    resultado = biblioteca.devolver_libro("978-0-13-468599-1", "0926400615")
    print(resultado)

    # ─── Verificar que el libro está disponible nuevamente ───
    print(f"\n── Estado del libro devuelto ──")
    print(f"  {libro1}")

    # ─── Consultar préstamos activos después de devolución ───
    print("\n── Préstamos activos de María López (después de devolución) ──")
    prestamos_maria = biblioteca.consultar_prestamos_activos("0926400615")
    if prestamos_maria:
        for prestamo in prestamos_maria:
            print(f"  → {prestamo}")
    else:
        print("  (Sin préstamos activos)")

    # ─── Ahora el libro puede prestarse de nuevo ───
    print("\n── Prestando el libro devuelto a otro estudiante ──")
    resultado = biblioteca.prestar_libro(
        "978-0-13-468599-1", "0912345678", "2026-04-16", "2026-04-30"
    )
    print(resultado)

    # ─── Estado final ───
    print(f"\n{'=' * 60}")
    print(f"  {biblioteca}")
    print(f"{'=' * 60}")


if __name__ == "__main__":
    main()
```

---

### 4.5 Salida Esperada

Al ejecutar `python main.py`, deberías obtener:

```
============================================================
  SISTEMA DE GESTIÓN DE BIBLIOTECA UNEMI
============================================================

Biblioteca 'Biblioteca Central UNEMI' | Libros: 0 | Estudiantes: 0 | Préstamos: 0

── Registrando libros ──
  ✓ Libro registrado: El Principito
  ✓ Libro registrado: Cien Años de Soledad
  ✓ Libro registrado: Don Quijote de la Mancha

── Registrando estudiantes ──
  ✓ Estudiante registrado: María López
  ✓ Estudiante registrado: Carlos Ramírez

Biblioteca 'Biblioteca Central UNEMI' | Libros: 3 | Estudiantes: 2 | Préstamos: 0

── Realizando préstamos ──
  ✓ Préstamo registrado: 'El Principito' → María
  ✓ Préstamo registrado: 'Cien Años de Soledad' → María
  ✓ Préstamo registrado: 'Don Quijote de la Mancha' → Carlos

── Intentando prestar libro ya prestado ──
  ✗ Error: El libro 'El Principito' no está disponible

── Préstamos activos de María López ──
  → Préstamo [ACTIVO]: El Principito → María López | Desde: 2026-04-15 | Hasta: 2026-04-29
  → Préstamo [ACTIVO]: Cien Años de Soledad → María López | Desde: 2026-04-15 | Hasta: 2026-05-01

── Devolviendo un libro ──
  ✓ Devolución registrada: 'El Principito'

── Estado del libro devuelto ──
  [978-0-13-468599-1] El Principito - Antoine de Saint-Exupéry (Disponible)

── Préstamos activos de María López (después de devolución) ──
  → Préstamo [ACTIVO]: Cien Años de Soledad → María López | Desde: 2026-04-15 | Hasta: 2026-05-01

── Prestando el libro devuelto a otro estudiante ──
  ✓ Préstamo registrado: 'El Principito' → Carlos

============================================================
  Biblioteca 'Biblioteca Central UNEMI' | Libros: 3 | Estudiantes: 2 | Préstamos: 4
============================================================
```

> 💡 **Verifica tu salida**: Si tu resultado coincide con el esperado, ¡felicitaciones! Has completado exitosamente la transcripción del diseño UML a código Python funcional.

---

## 4.6 Verificación de Requerimientos

Comprobemos que el código cumple con **todos** los requerimientos:

| ID | Requerimiento | ¿Cumplido? | ¿Dónde se evidencia? |
|----|--------------|------------|----------------------|
| RF-01 | Registrar libros | ✅ | `biblioteca.registrar_libro(libro1)` |
| RF-02 | Registrar estudiantes | ✅ | `biblioteca.registrar_estudiante(est1)` |
| RF-03 | Registrar préstamo | ✅ | `biblioteca.prestar_libro(...)` |
| RF-04 | Validar disponibilidad | ✅ | Mensaje de error al intentar prestar libro ya prestado |
| RF-05 | Registrar devolución | ✅ | `biblioteca.devolver_libro(...)` |
| RF-06 | Consultar préstamos activos | ✅ | `biblioteca.consultar_prestamos_activos(cedula)` |

---

# CIERRE

## Resumen: ¿Qué Aprendimos Hoy?

| Fase | Habilidad Desarrollada | Concepto POO Aplicado |
|------|----------------------|----------------------|
| **Requerimientos** | Extraer clases y métodos de una narrativa | Abstracción |
| **Análisis** | Identificar atributos esenciales y descartar lo irrelevante | Abstracción |
| **Diseño UML** | Diagramar clases con visibilidad, tipos y relaciones | Encapsulamiento, Herencia |
| **Desarrollo** | Traducir UML a código Python funcional | Los 4 pilares en acción |

## Flujo Completo que Seguimos

```
  Problema           Entidades           Diagrama            Código
  del mundo    →     y relaciones   →    UML            →    Python
  real               (abstracción)       (diseño)            (implementación)

  FASE 1             FASE 2              FASE 3              FASE 4
  Requerimientos     Análisis            Diseño              Desarrollo
```

---

## 🏆 Desafío Extra (para estudiantes avanzados)

Si terminaste antes de las 2 horas, intenta estos desafíos:

### Nivel 1 — Fácil
Agrega una clase `Profesor` que herede de `Persona` y tenga el atributo `departamento`. Modifica `Biblioteca` para que también pueda prestar libros a profesores.

### Nivel 2 — Intermedio
Agrega un método `mostrar_catalogo()` a `Biblioteca` que muestre todos los libros ordenados alfabéticamente por título, indicando su estado (disponible/prestado).

### Nivel 3 — Avanzado
Implementa un sistema de multas: si la fecha actual es posterior a `fecha_devolucion`, el método `devolver_libro()` debe calcular los días de retraso y aplicar una multa de $0.50 por día.

---

## ✅ Rúbrica de Autoevaluación

Evalúa tu trabajo con la siguiente lista:

| Criterio | Sí | No |
|----------|----|----|
| Identifiqué al menos 4 clases del problema | ☐ | ☐ |
| Distinguí correctamente clases de atributos | ☐ | ☐ |
| Completé la tabla de abstracción antes de ver la solución | ☐ | ☐ |
| Mi diagrama UML tiene visibilidad (+, -, #) correcta | ☐ | ☐ |
| Mi diagrama incluye relaciones con cardinalidad | ☐ | ☐ |
| Implementé herencia (`Estudiante` hereda de `Persona`) | ☐ | ☐ |
| Usé encapsulamiento (atributos privados + `@property`) | ☐ | ☐ |
| Implementé `__str__` en todas las clases | ☐ | ☐ |
| Mi programa se ejecuta sin errores | ☐ | ☐ |
| La salida de mi programa coincide con la esperada | ☐ | ☐ |

**Escala:**
- **8-10 marcados**: Excelente — dominas las fases del desarrollo OO.
- **5-7 marcados**: Bien — repasa las secciones donde tuviste dificultad.
- **0-4 marcados**: Necesitas refuerzo — revisa las presentaciones de Semana 1-4.

---

## 📚 Errores Comunes a Evitar

| Error | ¿Por qué está mal? | Corrección |
|-------|-------------------|------------|
| `class Estudiante:` (sin herencia) | No reutiliza los atributos de Persona | `class Estudiante(Persona):` |
| `self.cedula = cedula` (sin guion bajo) | El atributo es público, viola encapsulamiento | `self._cedula = cedula` + `@property` |
| Duplicar `cedula, nombre, apellido` en `Estudiante.__init__` | No aprovecha la herencia | Usar `super().__init__(cedula, nombre, apellido)` |
| `libro.disponible = False` desde fuera de la clase | Rompe el encapsulamiento | Usar `libro.prestar()` |
| No validar disponibilidad antes de prestar | Permite prestar libros ya prestados | Verificar `if not libro.disponible:` primero |
