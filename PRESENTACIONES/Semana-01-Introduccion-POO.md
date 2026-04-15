# Semana 1 — Introducción a la Programación Orientada a Objetos

> **Unidad 1 · Tema 1** — Definiciones de la POO
> Programación Orientada a Objetos — UNEMI
> Lsi. Daniel Vera Paredes, Msc.

---

## 🎯 Objetivo de aprendizaje

Al finalizar esta clase, usted será capaz de **explicar con sus propias palabras** qué problema resuelve la POO, diferenciar los paradigmas de programación y aplicar los cuatro pilares en ejemplos cotidianos.

---

## Antes de empezar — Una pregunta para usted

> Abra su celular. Mire las aplicaciones que tiene instaladas: WhatsApp, Instagram, Spotify, el SGA de la UNEMI, un juego.
>
> Cada una de esas aplicaciones maneja miles de cosas: **usuarios, mensajes, canciones, playlists, notas, materias, profesores, notificaciones...**
>
> **Pregunta:** ¿Cómo cree que los desarrolladores organizaron toda esa información sin volverse locos?
>
> Tome 30 segundos y piense.

La respuesta es el tema de hoy. Y de toda esta materia.

---

## 1. El caos que la POO vino a resolver

Viajemos a 1985. Un programador necesita hacer un sistema para una universidad. Todo se hace con **variables sueltas y funciones**:

```python
# Forma antigua: programación procedural
nombre_estudiante1 = "Ana García"
edad_estudiante1 = 20
carrera_estudiante1 = "Ingeniería en Software"
promedio_estudiante1 = 8.5

nombre_estudiante2 = "Luis Torres"
edad_estudiante2 = 22
carrera_estudiante2 = "Sistemas"
promedio_estudiante2 = 7.2

nombre_estudiante3 = "María López"
# ... ¿y si tenemos 5.000 estudiantes?

def calcular_promedio(nota1, nota2, nota3):
    return (nota1 + nota2 + nota3) / 3

def esta_aprobado(promedio):
    return promedio >= 7
```

### 🧠 Pausa para pensar

> Mire ese código. ¿Qué problemas ve?
>
> - ¿Qué pasa si necesito agregar el **teléfono** de cada estudiante? (Tengo que crear otra variable por cada uno)
> - ¿Cómo sé que `promedio_estudiante1` pertenece a `nombre_estudiante1`? (Solo por convención del nombre)
> - ¿Y si accidentalmente asigno el promedio de Ana a Luis? (Nada me lo impide)

Estos problemas se vuelven **inmanejables** cuando el software crece. Y todo software crece.

### Ahora, la misma solución con POO:

```python
# Forma moderna: Programación Orientada a Objetos
class Estudiante:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera
        self.notas = []

    def agregar_nota(self, nota):
        self.notas.append(nota)

    def promedio(self):
        return sum(self.notas) / len(self.notas) if self.notas else 0

    def esta_aprobado(self):
        return self.promedio() >= 7


# Crear 3 estudiantes (o 5.000, misma lógica)
ana = Estudiante("Ana García", 20, "Ingeniería en Software")
luis = Estudiante("Luis Torres", 22, "Sistemas")
maria = Estudiante("María López", 19, "Computación")

ana.agregar_nota(8)
ana.agregar_nota(9)
print(f"{ana.nombre}: promedio {ana.promedio()}, aprobada: {ana.esta_aprobado()}")
# Ana García: promedio 8.5, aprobada: True
```

### 💡 ¿Qué cambió?

| Problema sin POO | Solución con POO |
|------------------|-----------------|
| Datos sueltos sin relación entre sí | Cada objeto agrupa **sus propios** datos |
| Funciones separadas de los datos | Los métodos viven **dentro** del objeto |
| Fácil mezclar datos de distintas entidades | Cada objeto protege **su** información |
| Agregar un campo = modificar TODO | Se agrega **una vez** en la clase |
| Difícil de escalar | 1 objeto o 10.000: misma estructura |

> **La POO organiza el código como organizamos el mundo real**: agrupando las cosas que van juntas.

---

## 2. Entonces, ¿qué es exactamente la POO?

La Programación Orientada a Objetos es un **paradigma** (una forma de pensar y escribir código) que modela el software como un conjunto de **objetos** que interactúan entre sí.

Cada objeto tiene tres aspectos:

```
┌──────────────────────────────────────────┐
│            OBJETO                        │
│                                          │
│  📦 SABE cosas    → atributos (datos)    │
│  ⚙️ HACE cosas    → métodos (acciones)   │
│  🏷️ ES algo       → pertenece a una clase│
│                                          │
└──────────────────────────────────────────┘
```

### La analogía que lo cambia todo: Clase = Molde, Objeto = Producto

Piense en una **fábrica de celulares**:

```
   PLANO (Clase)                        PRODUCTOS (Objetos)
┌────────────────────┐
│   Celular          │                  cel1 = Celular("iPhone", 128)
│ ─────────────────  │                  cel2 = Celular("Samsung", 256)
│   marca            │     ───►         cel3 = Celular("Xiaomi", 64)
│   almacenamiento   │
│ ─────────────────  │                  Cada uno tiene datos DIFERENTES,
│   llamar()         │                  pero TODOS tienen marca,
│   enviar_mensaje() │                  almacenamiento, y pueden llamar.
└────────────────────┘
```

- La **clase** es el plano. Se escribe **una vez**.
- El **objeto** es un producto fabricado con ese plano. Se crean **muchos**.
- Cada objeto tiene **sus propios valores**, pero la **misma estructura**.

### ⚡ Desafío relámpago #1

> Sin escribir código, identifique la **clase** y al menos **3 objetos** en cada caso:
>
> 1. Las canciones de su playlist de Spotify
> 2. Los chats de su WhatsApp
> 3. Las materias de su malla curricular
>
> ¿Qué **atributos** tendría cada clase? ¿Qué **métodos** (acciones) podría hacer cada objeto?

---

## 3. Contexto: ¿De dónde viene la POO?

La POO no nació de la nada. Fue una evolución natural:

| Década | Paradigma | Idea central | El código se organiza en... |
|--------|-----------|-------------|---------------------------|
| 1950s | **Imperativo** | Instrucciones paso a paso | Líneas secuenciales |
| 1960s | **Procedural** | Agrupar instrucciones en funciones | Funciones |
| 1970s | **Orientado a Objetos** | Agrupar datos + funciones en objetos | Clases y objetos |
| 1990s | **Funcional** | Todo son funciones puras sin estado | Funciones inmutables |

> **Python es multiparadigma**: soporta imperativo, funcional y orientado a objetos. En esta materia nos enfocamos en POO porque es el paradigma dominante en la industria para construir software escalable.

### ¿Por qué la POO domina el mercado laboral?

Porque el software moderno modela **entidades del mundo real**:

- **Uber**: tiene `Conductor`, `Pasajero`, `Viaje`, `Vehiculo`, `Pago`
- **Netflix**: tiene `Usuario`, `Pelicula`, `Serie`, `Suscripcion`, `Reproduccion`
- **SGA UNEMI**: tiene `Estudiante`, `Docente`, `Materia`, `Calificacion`, `Periodo`
- **Un juego**: tiene `Personaje`, `Arma`, `Mapa`, `Inventario`, `Mision`

Cada una de esas entidades es una **clase**. Cada dato concreto es un **objeto**. Usted ya piensa en objetos — solo necesita aprender a expresarlo en código.

---

## 4. Los cuatro pilares de la POO

Estos cuatro conceptos son el corazón de la POO. No los memorice como definiciones. **Entienda qué problema resuelve cada uno**.

---

### Pilar 1 — Abstracción: "Quedarse solo con lo que importa"

Cuando usted describe a una persona, ¿qué datos incluye? Depende del **contexto**:

- Para un **hospital**: nombre, edad, tipo de sangre, alergias
- Para la **UNEMI**: nombre, matrícula, carrera, promedio
- Para **Instagram**: username, foto, bio, seguidores

Es la **misma persona**, pero la describimos diferente según lo que necesitemos.

```python
# Sistema de salud → lo que importa del paciente
class Paciente:
    def __init__(self, nombre, edad, tipo_sangre):
        self.nombre = nombre
        self.edad = edad
        self.tipo_sangre = tipo_sangre

# Sistema universitario → lo que importa del MISMO ser humano
class Estudiante:
    def __init__(self, nombre, matricula, carrera):
        self.nombre = nombre
        self.matricula = matricula
        self.carrera = carrera
```

> **Abstracción** = elegir solo las características **relevantes** para el problema. Lo que no importa, no se modela.

### 🧠 Pausa para pensar

> Si usted tuviera que modelar a un **docente** para el SGA de la UNEMI, ¿qué atributos incluiría? ¿Incluiría su color favorito? ¿Su comida preferida? ¿Por qué sí o por qué no?

---

### Pilar 2 — Encapsulamiento: "Protege tus datos, controla el acceso"

Piense en un **cajero automático**:
- Usted puede **consultar saldo** y **retirar dinero** ✅
- Usted NO puede **abrir la caja fuerte** directamente ❌

El cajero **encapsula** el dinero y le da una **interfaz controlada** (la pantalla y los botones). Por dentro, nadie toca el dinero directamente.

```python
class CuentaBancaria:
    def __init__(self, titular, saldo_inicial):
        self.titular = titular
        self.__saldo = saldo_inicial   # PRIVADO: nadie accede directo

    def depositar(self, monto):
        if monto > 0:
            self.__saldo += monto
            print(f"Depósito de ${monto}. Nuevo saldo: ${self.__saldo}")

    def retirar(self, monto):
        if 0 < monto <= self.__saldo:
            self.__saldo -= monto
            print(f"Retiro de ${monto}. Nuevo saldo: ${self.__saldo}")
            return monto
        print("❌ Fondos insuficientes")
        return 0

    def consultar_saldo(self):
        return self.__saldo


cuenta = CuentaBancaria("Ana", 1000)
cuenta.depositar(500)          # Depósito de $500. Nuevo saldo: $1500
cuenta.retirar(200)            # Retiro de $200. Nuevo saldo: $1300
print(cuenta.consultar_saldo())  # 1300

# cuenta.__saldo = 999999  ← ¡NO FUNCIONA! El dato está protegido.
```

> **¿Por qué importa?** Si cualquier parte del programa pudiera modificar el saldo directamente, sería imposible garantizar que los datos sean correctos. El encapsulamiento impone **reglas**.

---

### Pilar 3 — Herencia: "Reutilizar y especializar"

Si ya tiene una clase `Vehiculo` que sabe encender, apagar y moverse, ¿por qué reescribir todo eso para `Auto`, `Moto` y `Camion`? Mejor que **hereden** lo común y agreguen lo propio.

```python
class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.encendido = False

    def encender(self):
        self.encendido = True
        print(f"🚗 {self.marca} {self.modelo} encendido.")

# Auto HEREDA todo de Vehiculo y agrega algo propio
class Auto(Vehiculo):
    def __init__(self, marca, modelo, num_puertas):
        super().__init__(marca, modelo)  # llama al constructor del padre
        self.num_puertas = num_puertas

# Moto HEREDA todo de Vehiculo y agrega algo propio
class Moto(Vehiculo):
    def __init__(self, marca, modelo, cilindrada):
        super().__init__(marca, modelo)
        self.cilindrada = cilindrada


mi_auto = Auto("Toyota", "Corolla", 4)
mi_moto = Moto("Honda", "CBR", 600)

mi_auto.encender()  # 🚗 Toyota Corolla encendido.
mi_moto.encender()  # 🚗 Honda CBR encendido.
# Ambos pueden encender porque lo HEREDARON de Vehiculo
```

> **Regla de oro para saber si debe usar herencia:**
> Diga en voz alta: *"X **es un tipo de** Y"*.
> - Auto **es un** Vehículo ✅ → Herencia
> - Motor **es un** Vehículo ❌ → Motor es **parte de** un vehículo (eso es composición, no herencia)

### 🧠 Pausa para pensar

> ¿Cuál de estas relaciones usaría herencia?
> 1. `Perro` y `Animal`
> 2. `Rueda` y `Bicicleta`
> 3. `Profesor` y `Persona`
> 4. `Pantalla` y `Celular`
>
> **Pista:** solo donde pueda decir "es un tipo de".

---

### Pilar 4 — Polimorfismo: "Mismo mensaje, diferente respuesta"

Del griego: *poli* (muchas) + *morfos* (formas). Un mismo método se **comporta diferente** según qué tipo de objeto lo ejecute.

```python
class Perro:
    def hacer_sonido(self):
        return "¡Guau!"

class Gato:
    def hacer_sonido(self):
        return "¡Miau!"

class Pato:
    def hacer_sonido(self):
        return "¡Cuac!"


animales = [Perro(), Gato(), Pato()]

for animal in animales:
    print(animal.hacer_sonido())
# ¡Guau!
# ¡Miau!
# ¡Cuac!
```

### 💡 ¿Por qué esto es poderoso?

El ciclo `for` **no sabe ni le importa** qué tipo de animal es cada uno. Solo dice *"haz tu sonido"* y **cada objeto responde a su manera**.

Si mañana agregamos `Vaca`, el ciclo funciona **sin modificarlo**. Eso es polimorfismo: **código que no se rompe** cuando crecen los tipos de datos.

---

## 5. Los 4 pilares trabajando juntos — Ejemplo integrador

Volvamos al escenario del inicio de la clase, pero ahora aplicado a algo que ustedes conocen: **un sistema de gestión académica como el SGA**:

```python
# ═══════════════════════════════════════════════
# ABSTRACCIÓN: modelamos solo lo relevante para el SGA
# ═══════════════════════════════════════════════
class PersonaUniversitaria:
    def __init__(self, nombre, cedula):
        self.nombre = nombre
        self._cedula = cedula          # protegido
        self.__historial = []          # ENCAPSULAMIENTO: lista privada

    def registrar_actividad(self, actividad):
        self.__historial.append(actividad)

    def ver_historial(self):
        return self.__historial.copy()   # devuelve copia, no la lista original

    def presentarse(self):
        return f"{self.nombre}"

# ═══════════════════════════════════════════════
# HERENCIA: tipos específicos
# ═══════════════════════════════════════════════
class Estudiante(PersonaUniversitaria):
    def __init__(self, nombre, cedula, matricula, carrera):
        super().__init__(nombre, cedula)
        self.matricula = matricula
        self.carrera = carrera
        self.notas = []

    def agregar_nota(self, nota):
        if 0 <= nota <= 10:
            self.notas.append(nota)
            self.registrar_actividad(f"Nota registrada: {nota}")

    @property
    def promedio(self):
        return sum(self.notas) / len(self.notas) if self.notas else 0

    # POLIMORFISMO: cada tipo se presenta diferente
    def presentarse(self):
        estado = "✅ Aprobado" if self.promedio >= 7 else "⚠️ En riesgo"
        return f"[Estudiante] {self.nombre} — {self.carrera} — Promedio: {self.promedio:.1f} {estado}"

class Docente(PersonaUniversitaria):
    def __init__(self, nombre, cedula, especialidad):
        super().__init__(nombre, cedula)
        self.especialidad = especialidad
        self.materias = []

    def asignar_materia(self, materia):
        self.materias.append(materia)
        self.registrar_actividad(f"Materia asignada: {materia}")

    # POLIMORFISMO: misma función, diferente comportamiento
    def presentarse(self):
        return f"[Docente] {self.nombre} — Esp: {self.especialidad} — Materias: {len(self.materias)}"


# ═══════════════════════════════════════════════
# PROGRAMA PRINCIPAL
# ═══════════════════════════════════════════════
e1 = Estudiante("Ana García", "0912345678", "EST-001", "Ing. Software")
e1.agregar_nota(8)
e1.agregar_nota(9)
e1.agregar_nota(7)

e2 = Estudiante("Luis Torres", "0987654321", "EST-002", "Sistemas")
e2.agregar_nota(5)
e2.agregar_nota(6)

d1 = Docente("Daniel Vera", "0911111111", "Desarrollo de Software")
d1.asignar_materia("POO")
d1.asignar_materia("Ingeniería de Software")

# POLIMORFISMO en acción: un solo ciclo para diferentes tipos
personas = [e1, e2, d1]
print("=" * 60)
print(" SISTEMA DE GESTIÓN ACADÉMICA — UNEMI")
print("=" * 60)
for persona in personas:
    print(persona.presentarse())
print("=" * 60)

# ENCAPSULAMIENTO en acción: acceso controlado al historial
print(f"\nHistorial de {e1.nombre}: {e1.ver_historial()}")
```

**Salida:**
```
============================================================
 SISTEMA DE GESTIÓN ACADÉMICA — UNEMI
============================================================
[Estudiante] Ana García — Ing. Software — Promedio: 8.0 ✅ Aprobado
[Estudiante] Luis Torres — Sistemas — Promedio: 5.5 ⚠️ En riesgo
[Docente] Daniel Vera — Esp: Desarrollo de Software — Materias: 2
============================================================

Historial de Ana García: ['Nota registrada: 8', 'Nota registrada: 9', 'Nota registrada: 7']
```

### Identifique cada pilar en el ejemplo:

| Pilar | ¿Dónde se ve? |
|-------|--------------|
| **Abstracción** | Modelamos solo nombre, cédula, carrera, notas — no el color de ojos ni la dirección |
| **Encapsulamiento** | `__historial` es privado, solo se accede con `ver_historial()` que devuelve una copia |
| **Herencia** | `Estudiante` y `Docente` heredan de `PersonaUniversitaria` |
| **Polimorfismo** | El `for` llama a `presentarse()` y cada tipo responde diferente |

---

## 6. Errores conceptuales frecuentes

Estos errores los cometen incluso programadores con experiencia. Conózcalos ahora para no caer en ellos:

| ❌ Error | ✅ Lo correcto | 💡 Cómo recordarlo |
|----------|---------------|-------------------|
| "POO es un lenguaje" | Es un **paradigma**. Python, Java, C++ son lenguajes que lo soportan. | "POO es una forma de PENSAR, no un idioma" |
| "Clase y objeto es lo mismo" | La clase es el **plano**; el objeto es la **construcción**. | "La clase es la receta, el objeto es el pastel" |
| "Herencia sirve para todo" | Solo cuando hay relación **"es un tipo de"**. Para "tiene un", se usa composición. | "Dígalo en voz alta: ¿X es un tipo de Y?" |
| "Encapsulamiento = hacer todo privado" | Es **controlar** el acceso, no bloquearlo. Lo público también es parte del diseño. | "El cajero muestra la pantalla, oculta la caja fuerte" |
| "Polimorfismo es difícil" | Ya lo usa sin saberlo: `print()` funciona con strings, números, listas... | "Mismo botón de PLAY, diferente canción" |

---

## 7. ¿Por qué debería importarle esta materia?

Seamos honestos: no estamos aquí solo por aprobar un examen.

La POO es la base de **casi todo el software profesional** que se construye hoy:

- **Desarrollo web** (Django, Flask, Express, Spring) → todo es clases y objetos
- **Aplicaciones móviles** (Flutter, Swift, Kotlin) → todo es clases y objetos
- **Inteligencia artificial** (TensorFlow, PyTorch) → modelos como objetos
- **Videojuegos** (Unity, Unreal) → personajes, armas, mundos como objetos
- **Sistemas empresariales** → cada entidad del negocio es una clase

**Si domina la POO, puede trabajar en cualquiera de estos campos.** No es una materia más. Es el cimiento de su carrera.

---

## Resumen visual

```
                         ┌──── POO ────┐
                         │             │
              ¿Qué resuelve?     ¿Cómo funciona?
                   │                   │
          Organizar código      4 Pilares
          como el mundo real         │
                              ┌──────┼──────┬──────────┐
                          Abstracc. Encaps. Herencia Polimorf.
                              │      │       │         │
                          Modelar  Proteger Reutilizar Flexibil.
                          lo       datos    código     de
                          esencial                     comportam.
```

---

## Actividad de cierre

### Parte A — Reflexión (individual, 5 minutos)
> En sus propias palabras y con un **ejemplo de su vida diaria** (que NO sea los vistos en clase), explique cada pilar de la POO. Use algo que usted use todos los días: una app, un servicio, un lugar.

### Parte B — Desafío grupal (equipos de 3, 15 minutos)
> Elijan UNA de estas situaciones:
> - Un sistema de delivery de comida (como PedidosYa)
> - Un sistema de streaming de música (como Spotify)
> - Un sistema de matrícula universitaria
>
> **Identifiquen**: ¿Qué clases necesitarían? ¿Qué atributos y métodos tendría cada una? ¿Dónde aplicarían cada pilar?
>
> No escriban código. Solo piensen en la **estructura**. Eso es pensar en objetos.

---

## Próxima semana

La próxima clase dejaremos de hablar de la POO en abstracto y **construiremos clases desde cero** en Python. Aprenderá la sintaxis exacta: cómo definir una clase, crear objetos, usar `self`, proteger datos con niveles de acceso, y crear métodos especiales.

**Todo lo que vimos hoy en teoría, la semana que viene lo haremos con código.**

---

## Bibliografía

- Schach, S. (2006). *Ingeniería de Software Clásica y Orientada a Objetos*. McGraw-Hill.
- Lass Orellana, C. (2005). *Programación Orientada a Objetos*. Universidad de Milagro.
- Lutz, M. (2013). *Learning Python*. 5th ed. O'Reilly Media.
- Python Software Foundation. *The Python Tutorial*. [docs.python.org/3/tutorial](https://docs.python.org/3/tutorial/)
