# Semana 2 — Clases y Objetos: Construyendo con código

> **Unidad 1 · Tema 2** — Definiciones de la POO  
> Programación Orientada a Objetos — UNEMI  
> Lsi. Daniel Vera Paredes, Msc.

---

## 🎯 Objetivo de aprendizaje

Al finalizar esta clase, usted será capaz de **definir clases en Python**, crear objetos, usar `self` correctamente, diferenciar atributos de clase e instancia, controlar el acceso a los datos y crear métodos especiales.

---

## Antes de empezar — Conectemos con la semana pasada

> La semana pasada hablamos de los **4 pilares de la POO** y del concepto de clase y objeto.
>
> Hoy vamos a **ensuciarnos las manos**: escribiremos clases reales en Python, pieza por pieza.
>
> Pero primero, una pregunta rápida:
>
> **¿Qué tienen en común TODAS las cuentas de Instagram?**
>
> Todas tienen un nombre de usuario, una foto de perfil, una cantidad de seguidores, una biografía, una lista de publicaciones...
>
> Esa "plantilla" que describe lo que toda cuenta tiene → es una **clase**.  
> SU cuenta personal, con SUS datos concretos → es un **objeto**.
>
> Hoy vamos a aprender a construir esas plantillas en Python.

---

## 1. Clase vs. Objeto — La diferencia definitiva

Antes de escribir una sola línea, asegurémonos de que la diferencia esté absolutamente clara:

| | Clase | Objeto |
|--|-------|--------|
| **¿Qué es?** | Una plantilla / un plano | Una instancia concreta del plano |
| **¿Cuántos hay?** | Se define **una** vez | Se crean **muchos** a partir de ella |
| **¿Dónde vive?** | En el código fuente | En la memoria del programa (cuando se ejecuta) |
| **Analogía** | La receta de un pastel | Cada pastel que horneas con esa receta |
| **Otra analogía** | El formulario vacío de matrícula | Tu formulario llenado con tus datos |
| **En código** | `class Estudiante:` | `e1 = Estudiante("Ana", 20)` |

```
CLASE: Estudiante                 OBJETOS (instancias)
┌───────────────────┐
│ nombre             │            e1 → nombre="Ana", edad=20
│ edad               │  ──crear──►  e2 → nombre="Luis", edad=22
│ carrera            │            e3 → nombre="María", edad=19
├───────────────────┤
│ matricularse()     │            Cada objeto tiene sus PROPIOS
│ estudiar()         │            valores, pero TODOS comparten
│ presentarse()      │            la misma estructura.
└───────────────────┘
```

### 🧠 Pausa para pensar

> Si `Cancion` es una clase con atributos `titulo`, `artista`, `duracion`, `reproducciones`:
> - ¿`"Despacito"` es una clase o un objeto?
> - ¿Puedo crear dos canciones con el mismo título pero diferente artista?
> - ¿Quién tiene más atributos: la clase o el objeto?

---

## 2. Anatomía de una clase en Python — Pieza por pieza

Vamos a construir una clase real **anotando cada pieza**:

```python
class Estudiante:                          # ① Definición de la clase
    universidad = "UNEMI"                  # ② Atributo de CLASE

    def __init__(self, nombre, edad):      # ③ Constructor
        self.nombre = nombre               # ④ Atributos de INSTANCIA
        self.edad = edad
        self._materias = []                # ⑤ Atributo protegido

    def matricularse(self, materia):       # ⑥ Método de instancia
        self._materias.append(materia)
        print(f"{self.nombre} se matriculó en {materia}")

    def presentarse(self):                 # ⑦ Otro método
        return f"Soy {self.nombre}, tengo {self.edad} años, estudio en {self.universidad}"
```

Ahora vamos pieza por pieza:

### ① `class NombreClase:`

La palabra `class` define una nueva clase. El nombre se escribe en **PascalCase**:

```python
class MiClase:       # ✅ Correcto — PascalCase
class mi_clase:      # ❌ Incorrecto — eso es para variables y funciones
class miclase:       # ❌ Incorrecto — difícil de leer
```

### ② Atributos de clase (compartidos)

Se definen **fuera** del constructor, directamente en el cuerpo de la clase. **Todos** los objetos comparten el mismo valor.

```python
class Estudiante:
    universidad = "UNEMI"   # TODOS los estudiantes comparten esto
```

### ③ El constructor `__init__`

Es el método que Python ejecuta **automáticamente** cuando creamos un objeto. Su trabajo: **inicializar los atributos** de ese objeto en particular.

```python
def __init__(self, nombre, edad):
    self.nombre = nombre    # guarda "nombre" DENTRO del objeto
    self.edad = edad        # guarda "edad" DENTRO del objeto
```

> **¿Por qué `__init__`?** Los métodos con doble guión bajo (`__nombre__`) son "métodos mágicos" (*dunder methods*). `__init__` viene de *initialize* (inicializar). Python lo llama solo cuando creas un objeto.

### ④ Atributos de instancia (propios)

Se definen **dentro** del constructor con `self.nombre_atributo`. Cada objeto tiene **su propia copia**.

### ⑤ `self` — La pieza que más confunde (y más importa)

`self` es una referencia al **objeto que está ejecutando el método**. Es lo que conecta cada método con los datos de ese objeto específico.

```python
# Cuando escribimos:
e1 = Estudiante("Ana", 20)
e1.presentarse()

# Python internamente hace:
Estudiante.presentarse(e1)  # 'self' recibe a 'e1'
```

**Piénselo así:** cuando `e1` llama a `presentarse()`, Python le dice al método *"oye, el que te está llamando es e1"*. Ese "e1" es `self`.

**Regla práctica:** todo método de instancia lleva `self` como **primer parámetro**, pero al llamar al método **no lo pasamos** — Python lo hace por nosotros.

### ⑥⑦ Métodos

Son funciones que pertenecen a la clase. Siempre reciben `self` como primer parámetro. Pueden acceder a los atributos del objeto con `self.atributo`.

---

## 3. Creando y usando objetos — Manos al código

```python
# Crear objetos (instanciar la clase)
e1 = Estudiante("Ana", 20)
e2 = Estudiante("Luis", 22)

# Usar métodos
e1.matricularse("POO")          # Ana se matriculó en POO
e2.matricularse("Base de Datos") # Luis se matriculó en Base de Datos

# Acceder a atributos
print(e1.nombre)                 # Ana
print(e2.edad)                   # 22

# Atributo de clase — se accede desde la clase o desde cualquier objeto
print(Estudiante.universidad)    # UNEMI
print(e1.universidad)            # UNEMI

# Cada objeto es independiente
print(e1.presentarse())  # Soy Ana, tengo 20 años, estudio en UNEMI
print(e2.presentarse())  # Soy Luis, tengo 22 años, estudio en UNEMI
```

### ⚡ Desafío relámpago #1

> Sin ejecutar el código, ¿qué imprime esto?
> ```python
> e3 = Estudiante("María", 19)
> e3.matricularse("Redes")
> e3.matricularse("POO")
> print(len(e3._materias))
> ```
> ¿Y si luego hacemos `e4 = Estudiante("Carlos", 21)`, cuántas materias tiene `e4`?

---

## 4. Atributos de clase vs. de instancia — La diferencia que importa

Este es un punto donde **muchos** estudiantes se confunden. Veámoslo con un ejemplo diseñado para provocar el error:

```python
class Contador:
    total = 0                    # atributo de CLASE (compartido)

    def __init__(self, nombre):
        self.nombre = nombre     # atributo de INSTANCIA (propio)
        Contador.total += 1      # cada nuevo objeto incrementa el total


c1 = Contador("Primero")
c2 = Contador("Segundo")
c3 = Contador("Tercero")

print(c1.nombre)          # Primero     ← propio de c1
print(c2.nombre)          # Segundo     ← propio de c2
print(Contador.total)     # 3           ← compartido por TODOS
print(c1.total)           # 3           ← es el mismo valor
print(c3.total)           # 3           ← es el mismo valor
```

### La tabla que no debe olvidar

| Característica | Atributo de CLASE | Atributo de INSTANCIA |
|----------------|-------------------|-----------------------|
| Se define en | El cuerpo de la clase | Dentro de `__init__` con `self.` |
| Se comparte | ✅ Sí, entre todos los objetos | ❌ No, cada objeto tiene su copia |
| Se accede con | `Clase.atributo` o `objeto.atributo` | Solo `objeto.atributo` |
| Se modifica con | `Clase.atributo = valor` | `objeto.atributo = valor` |
| Uso típico | Contadores, configuraciones, constantes | Datos propios de cada objeto |

### 🧠 Pausa para pensar

> ¿Qué pasa si hago `c1.total = 99`? ¿Cambia el total para c2 y c3 también?
>
> **Respuesta:** No. Python crea un **atributo de instancia** en c1 que "oculta" el de clase. `c2.total` y `c3.total` siguen siendo 3. Este es uno de los errores más sutiles de Python.

---

## 5. Niveles de acceso — Público, protegido, privado

A diferencia de Java o C++ que tienen palabras clave `private` y `protected`, Python usa una **convención de nombres**:

```python
class Empleado:
    def __init__(self, nombre, salario, clave_acceso):
        self.nombre = nombre           # público:    acceso libre
        self._salario = salario        # protegido:  "no toques desde fuera"
        self.__clave = clave_acceso    # privado:    Python impide acceso directo
```

| Convención | Prefijo | ¿Accesible desde fuera? | Significado real |
|------------|---------|:-----------------------:|-----------------|
| Público | (ninguno) | ✅ Sí | "Está diseñado para que lo uses" |
| Protegido | `_` | ⚠️ Sí, pero no deberías | "Funciona, pero es como leer el diario de alguien" |
| Privado | `__` | ❌ No directamente | Python lo renombra internamente (*name mangling*) |

### ¿Cómo funciona `__` (privado)?

```python
emp = Empleado("Ana", 3000, "abc123")

print(emp.nombre)       # ✅ Ana
print(emp._salario)     # ⚠️ 3000 (funciona, pero NO es buena práctica)
# print(emp.__clave)    # ❌ AttributeError

# Python internamente lo renombra a _Empleado__clave
print(emp._Empleado__clave)  # abc123 — NUNCA haga esto en código real
```

> **En resumen:** use `__` para datos que realmente deben ser privados y proporcione métodos para acceder a ellos de forma controlada.

---

## 6. `@property` — Acceso elegante a datos privados

En lugar de hacer métodos `get_saldo()` y `set_saldo()` como en Java, Python ofrece algo más natural:

```python
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.__precio = precio          # dato privado

    @property
    def precio(self):                   # getter: se accede como atributo
        return self.__precio

    @precio.setter
    def precio(self, nuevo_precio):     # setter: se asigna como atributo
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print("❌ El precio debe ser positivo")


p = Producto("Laptop", 899.99)
print(p.precio)          # 899.99  ← PARECE un atributo normal
p.precio = 950           # ← PARECE una asignación normal
p.precio = -100          # ❌ El precio debe ser positivo (¡se validó!)
print(p.precio)          # 950     ← el valor inválido no se guardó
```

### 💡 ¿Por qué @property y no simplemente un atributo público?

Porque le permite **agregar validación** sin cambiar cómo se usa el objeto. El código que usa `p.precio` no necesita saber que por detrás hay un método validando. Eso es **encapsulamiento real**.

---

## 7. Métodos especiales (dunder methods) — Que sus objetos se comporten como nativos

Python tiene métodos "mágicos" que permiten que sus objetos se comporten como los tipos que ya conoce (`int`, `str`, `list`):

```python
class Fraccion:
    def __init__(self, numerador, denominador):
        self.num = numerador
        self.den = denominador

    def __str__(self):
        """Se ejecuta cuando hacemos print() o str()"""
        return f"{self.num}/{self.den}"

    def __repr__(self):
        """Representación técnica (para debugging)"""
        return f"Fraccion({self.num}, {self.den})"

    def __add__(self, otra):
        """Permite usar el operador + entre fracciones"""
        nuevo_num = self.num * otra.den + otra.num * self.den
        nuevo_den = self.den * otra.den
        return Fraccion(nuevo_num, nuevo_den)

    def __eq__(self, otra):
        """Permite comparar fracciones con =="""
        return self.num * otra.den == otra.num * self.den


f1 = Fraccion(1, 2)
f2 = Fraccion(3, 4)

print(f1)          # 1/2       ← usa __str__
print(f1 + f2)     # 10/8     ← usa __add__
print(f1 == Fraccion(2, 4))  # True  ← usa __eq__
```

### Referencia rápida de dunder methods

| Método | Se activa cuando... | Ejemplo que lo dispara |
|--------|---------------------|----------------------|
| `__init__` | Se crea un objeto | `obj = MiClase()` |
| `__str__` | Se imprime el objeto | `print(obj)` |
| `__repr__` | Se inspecciona en consola/debug | `>>> obj` |
| `__add__` | Se usa `+` | `obj1 + obj2` |
| `__eq__` | Se usa `==` | `obj1 == obj2` |
| `__len__` | Se usa `len()` | `len(obj)` |
| `__lt__` | Se usa `<` | `obj1 < obj2` |

> **Clave**: cuando implementa `__str__`, su objeto deja de mostrar `<__main__.Fraccion object at 0x...>` y muestra algo legible. Es una mejora que se nota inmediatamente.

---

## 8. Ejemplo integrador — Sistema de notas de la UNEMI

Construyamos paso a paso un ejemplo que integre **todo** lo aprendido hoy. Lea cada comentario:

```python
class Materia:
    """Representa una materia con sus calificaciones."""

    total_materias = 0   # atributo de clase — cuenta cuántas materias existen

    def __init__(self, nombre, creditos):
        self.nombre = nombre
        self.creditos = creditos
        self.__notas = []              # privado: las notas se controlan
        Materia.total_materias += 1

    def agregar_nota(self, nota):
        if 0 <= nota <= 10:
            self.__notas.append(nota)
        else:
            print(f"❌ Nota inválida: {nota}. Debe estar entre 0 y 10.")

    @property
    def promedio(self):
        if not self.__notas:
            return 0
        return sum(self.__notas) / len(self.__notas)

    @property
    def aprobado(self):
        return self.promedio >= 7

    def __str__(self):
        estado = "✅ APROBADO" if self.aprobado else "❌ REPROBADO"
        return f"{self.nombre}: promedio {self.promedio:.1f} — {estado}"


class Estudiante:
    """Representa un estudiante con sus materias."""

    def __init__(self, nombre, matricula):
        self.nombre = nombre
        self.matricula = matricula
        self._materias = []

    def inscribir(self, materia):
        self._materias.append(materia)

    @property
    def promedio_general(self):
        if not self._materias:
            return 0
        total_ponderado = sum(m.promedio * m.creditos for m in self._materias)
        total_creditos = sum(m.creditos for m in self._materias)
        return total_ponderado / total_creditos if total_creditos > 0 else 0

    def reporte(self):
        print(f"\n{'='*55}")
        print(f" REPORTE ACADÉMICO — {self.nombre}")
        print(f" Matrícula: {self.matricula}")
        print(f"{'='*55}")
        for m in self._materias:
            print(f"  {m}")                    # usa __str__ de Materia
        print(f"{'─'*55}")
        print(f"  Promedio general ponderado: {self.promedio_general:.2f}")
        print(f"{'='*55}")


# ═══════════════════════════════════════════════
# PROGRAMA PRINCIPAL
# ═══════════════════════════════════════════════
poo = Materia("POO", 4)
poo.agregar_nota(8)
poo.agregar_nota(7)
poo.agregar_nota(9)

bd = Materia("Base de Datos", 3)
bd.agregar_nota(6)
bd.agregar_nota(5)

redes = Materia("Redes", 3)
redes.agregar_nota(8)
redes.agregar_nota(8)

est = Estudiante("María López", "EST-2026-001")
est.inscribir(poo)
est.inscribir(bd)
est.inscribir(redes)

est.reporte()
```

**Salida:**
```
=======================================================
 REPORTE ACADÉMICO — María López
 Matrícula: EST-2026-001
=======================================================
  POO: promedio 8.0 — ✅ APROBADO
  Base de Datos: promedio 5.5 — ❌ REPROBADO
  Redes: promedio 8.0 — ✅ APROBADO
───────────────────────────────────────────────────────
  Promedio general ponderado: 7.20
=======================================================
```

### 🧠 Identifique lo aprendido

> Recorra el ejemplo e identifique:
> - ¿Dónde hay un **atributo de clase**?
> - ¿Dónde se usa **@property**?
> - ¿Dónde se aplica **encapsulamiento** (`__`)?
> - ¿Qué dunder method permite que `print(m)` muestre algo legible?
> - ¿Qué pasa si intentamos `poo.agregar_nota(15)`?

---

## 9. Los 4 errores que todo principiante comete (y cómo evitarlos)

### Error 1: Olvidar `self` al asignar atributos

```python
class Persona:
    def __init__(self, nombre):
        nombre = nombre          # ❌ Solo crea una variable LOCAL, no guarda nada en el objeto

    def __init__(self, nombre):
        self.nombre = nombre     # ✅ Guarda el nombre DENTRO del objeto
```

**Cómo detectarlo:** si después de crear el objeto, `persona.nombre` da `AttributeError`, olvidó `self`.

### Error 2: No poner `self` como primer parámetro del método

```python
class Persona:
    def saludar():               # ❌ Falta self → explota al llamar
        print("Hola")

    def saludar(self):           # ✅ Correcto
        print(f"Hola, soy {self.nombre}")
```

**El error que verá:** `TypeError: saludar() takes 0 positional arguments but 1 was given`

### Error 3: Confundir la clase con el objeto

```python
# ❌ Usar la clase directamente
Estudiante.nombre              # Error: la CLASE no tiene nombre, los OBJETOS sí

# ✅ Primero crear un objeto
e1 = Estudiante("Ana", 20)
print(e1.nombre)               # Ana
```

### Error 4: Poner listas mutables como atributos de clase

```python
class Demo:
    lista = []              # ⚠️ ¡PELIGRO! Lista compartida por TODOS los objetos

    def agregar(self, item):
        self.lista.append(item)

d1 = Demo()
d2 = Demo()
d1.agregar("A")
print(d2.lista)   # ['A'] ← ¿¡d2 también tiene "A"!? 😱
```

**Solución:** las listas siempre van como atributos de instancia:

```python
class Demo:
    def __init__(self):
        self.lista = []     # ✅ Cada objeto tiene su PROPIA lista
```

---

## Resumen visual de la semana

```
Clase en Python
├── class NombreClase:                    ← PascalCase
│   ├── atributo_clase = valor            ← compartido por todos
│   ├── def __init__(self, ...):          ← constructor (automático)
│   │   ├── self.atributo = valor         ← público
│   │   ├── self._atributo = valor        ← protegido (convención)
│   │   └── self.__atributo = valor       ← privado (name mangling)
│   ├── def metodo(self, ...):            ← método de instancia
│   ├── @property                         ← getter elegante
│   │   def atributo(self):
│   └── def __str__(self):                ← método mágico
│
└── Uso:
    ├── obj = NombreClase(args)           ← crear objeto
    ├── obj.metodo()                      ← llamar método
    ├── obj.atributo                      ← acceder dato (o @property)
    └── print(obj)                        ← activa __str__
```

---

## Actividad de cierre

### Parte A — Construya su primera clase (individual, 20 min)
> Cree una clase `CuentaBancaria` que tenga:
> - Atributos: titular (público), saldo (privado), tipo de cuenta (público)
> - Métodos: `depositar(monto)`, `retirar(monto)`, `consultar_saldo()`
> - Validaciones: no se puede depositar montos negativos ni retirar más de lo disponible
> - Un `@property` para el saldo
> - Un `__str__` que muestre la información de la cuenta
>
> Cree al menos 2 objetos y pruébelos.

### Parte B — Para pensar (grupal, 10 min)
> Si tuvieran que agregar **transferencias entre cuentas**, ¿qué método agregarían? ¿Dónde validarían que la cuenta origen tiene fondos? ¿El método iría en `CuentaBancaria` o necesitarían otra clase?

---

## Próxima semana

La próxima clase aprenderemos **HTML y CSS** — la parte visual de las aplicaciones web. "¿Qué tiene que ver con POO?" Todo: las clases y objetos que construimos necesitan una interfaz para que los usuarios interactúen con ellos. Sin frontend, nuestro código es invisible.

---

## Bibliografía

- Lutz, M. (2013). *Learning Python*. 5th ed. O'Reilly Media.
- Python Software Foundation. *The Python Tutorial — Classes*. [docs.python.org/3/tutorial/classes.html](https://docs.python.org/3/tutorial/classes.html)
- Schach, S. (2006). *Ingeniería de Software Clásica y Orientada a Objetos*. McGraw-Hill.
- Lass Orellana, C. (2005). *Programación Orientada a Objetos*. Universidad de Milagro.
