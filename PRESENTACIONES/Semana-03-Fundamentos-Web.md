# Semana 3 — Fundamentos de la Programación Web (HTML y CSS)

> **Unidad 1 · Tema 3** — Definiciones de la POO  
> Programación Orientada a Objetos — UNEMI  
> Lsi. Daniel Vera Paredes, Msc.

---

## 🎯 Objetivo de aprendizaje

Al finalizar esta clase, usted será capaz de **crear una página web completa** con HTML semántico y CSS externo, y entender cómo estos conceptos se conectan directamente con la POO.

---

## Antes de empezar — ¿Qué tiene que ver la Web con la POO?

> Piense en cualquier aplicación que usa a diario: el SGA de la UNEMI, Instagram, una tienda online, un sistema bancario.
>
> Todas tienen dos partes:
> - Lo que usted **ve y toca** (la pantalla, los botones, los formularios) → **Frontend**
> - Lo que **pasa por detrás** (validaciones, cálculos, base de datos) → **Backend**
>
> Las clases y objetos que aprendimos en las semanas 1 y 2 viven en el **backend**. Pero sin frontend, nuestro código es **invisible**. Nadie puede usarlo.
>
> **Hoy aprenderemos a construir el frente de una aplicación**, la parte que los usuarios ven. La próxima semana conectaremos todo con diagramas UML.

```
┌────────────────────────────────────────────────────┐
│              Aplicación completa                    │
│                                                    │
│   Frontend (lo que se ve)     Backend (la lógica)  │
│   ┌──────────────────┐      ┌────────────────────┐ │
│   │ HTML → estructura│      │ Clases y Objetos   │ │
│   │ CSS  → estilos   │ ◄──► │ Base de datos     │ │
│   │ JS   → interacc. │      │ APIs              │ │
│   └──────────────────┘      └────────────────────┘ │
│                                                    │
│   ← HOY (Semana 3)          Semanas 1, 2, 4+  →   │
└────────────────────────────────────────────────────┘
```

---

## 1. ¿Cómo funciona la Web?

Cada vez que abre una página web, esto es lo que sucede (en milisegundos):

```
  USTED                        INTERNET                    SERVIDOR
┌──────────┐    petición HTTP    ┌───────┐    petición     ┌───────────┐
│Navegador │ ──────────────────► │  Red  │ ──────────────► │ Servidor  │
│(Chrome)  │                     │       │                 │ Web       │
│          │ ◄────────────────── │       │ ◄────────────── │(Apache,   │
│          │   respuesta HTML    │       │   HTML+CSS+JS   │ Nginx)    │
└──────────┘                     └───────┘                 └───────────┘
```

1. Usted escribe una URL en el navegador (por ejemplo, `www.unemi.edu.ec`)
2. El navegador envía una **petición HTTP** al servidor
3. El servidor responde con archivos **HTML**, **CSS** y **JavaScript**
4. El navegador **interpreta** esos archivos y muestra la página

> **Internet ≠ Web.** Internet es la red de computadoras. La Web es un servicio que funciona sobre Internet (como también lo son el email, WhatsApp, y streaming).

### Las 3 tecnologías del Frontend

| Tecnología | Rol | Analogía (construir una casa) |
|------------|-----|-------------------------------|
| **HTML** | Estructura y contenido | Los ladrillos, paredes, techo, puertas |
| **CSS** | Presentación y diseño | La pintura, los muebles, la decoración |
| **JavaScript** | Interactividad y lógica | La electricidad, las puertas automáticas |

---

## 2. HTML — La estructura de toda página web

HTML (*HyperText Markup Language*) **no es un lenguaje de programación**. Es un lenguaje de **marcado** que define la estructura de un documento usando **etiquetas**.

### 2.1 Estructura base de todo documento HTML

```html
<!DOCTYPE html>                        <!-- Declara que es HTML5 -->
<html lang="es">                       <!-- Raíz del documento -->

<head>                                 <!-- Información PARA el navegador (invisible) -->
    <meta charset="UTF-8">            <!-- Permite ñ, tildes, etc. -->
    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">
    <title>Mi Página</title>           <!-- Título en la pestaña -->
</head>

<body>                                 <!-- Todo lo VISIBLE al usuario -->
    <h1>Hola Mundo</h1>
    <p>Mi primera página web.</p>
</body>

</html>
```

> **Piénselo como un árbol:** `<html>` es la raíz, `<head>` y `<body>` son las ramas principales, y dentro hay más ramas (elementos anidados). Igual que la herencia en POO: estructura jerárquica.

### 2.2 Anatomía de un elemento HTML

```
    etiqueta de apertura         etiqueta de cierre
          │                            │
          ▼                            ▼
        <p class="intro"> Texto del párrafo </p>
             │                  │
          atributo          contenido
```

Tres partes: **apertura** → **contenido** → **cierre**.

Algunos elementos no tienen cierre (son *auto-cerrantes*): `<img>`, `<br>`, `<hr>`, `<input>`.

### 2.3 Elementos de bloque vs. en línea

| Tipo | Comportamiento | Ejemplos |
|------|----------------|----------|
| **Bloque** | Ocupa **todo** el ancho. El siguiente va **abajo**. | `<div>`, `<p>`, `<h1>`–`<h6>`, `<section>`, `<ul>` |
| **En línea** | Ocupa **solo** lo necesario. El siguiente va **al lado**. | `<span>`, `<a>`, `<strong>`, `<em>`, `<img>` |

```
Bloque:
┌──────────────────────────────────────┐
│ <div>  Ocupa todo el ancho           │
└──────────────────────────────────────┘
┌──────────────────────────────────────┐
│ <p>    El siguiente va abajo         │
└──────────────────────────────────────┘

En línea:
┌────────┐┌──────┐┌──────────────┐
│<span>  ││<a>   ││<strong>      │  ← Van uno al lado del otro
└────────┘└──────┘└──────────────┘
```

### 2.4 Etiquetas semánticas de HTML5

Las etiquetas semánticas dan **significado** a la estructura. No solo organizan visualmente — le dicen al navegador y a Google **qué es** cada sección.

```
┌─────────────────────────────────────┐
│           <header>                  │   Encabezado
├─────────────────────────────────────┤
│           <nav>                     │   Navegación
├───────────────────────┬─────────────┤
│                       │             │
│       <main>          │  <aside>    │   Contenido      Barra
│   ┌───────────────┐   │             │   principal      lateral
│   │  <article>    │   │             │
│   │   <section>   │   │             │
│   │   <section>   │   │             │
│   └───────────────┘   │             │
│                       │             │
├───────────────────────┴─────────────┤
│           <footer>                  │   Pie de página
└─────────────────────────────────────┘
```

| Etiqueta | Propósito |
|----------|-----------|
| `<header>` | Encabezado (logo, título, búsqueda) |
| `<nav>` | Enlaces de navegación |
| `<main>` | Contenido principal (solo 1 por página) |
| `<article>` | Contenido independiente |
| `<section>` | Agrupación temática |
| `<aside>` | Contenido complementario (barra lateral) |
| `<footer>` | Pie de página |

### 🧠 Pausa para pensar — Conexión con POO

> Un `<div>` y un `<section>` pueden verse **exactamente igual** en pantalla. La diferencia es el **significado**.
>
> ¿Le recuerda a algo de POO? Es como la **abstracción**: elegimos nombres que representan lo que el elemento **es**, no solo cómo se ve. Un `<nav>` comunica "esto es navegación" aunque visualmente sea un `<div>` con links.

### 2.5 Referencia rápida de elementos comunes

#### Encabezados y texto

```html
<h1>Título principal</h1>        <!-- Solo 1 por página -->
<h2>Subtítulo</h2>               <!-- Secciones principales -->
<h3>Sub-subtítulo</h3>           <!-- Subsecciones -->

<p>Un párrafo de texto.</p>
<strong>Negrita (importante)</strong>
<em>Cursiva (énfasis)</em>
<mark>Texto resaltado</mark>
<code>código en línea</code>
```

#### Listas

```html
<!-- Lista ordenada (numerada) -->
<ol>
    <li>Primero</li>
    <li>Segundo</li>
</ol>

<!-- Lista desordenada (viñetas) -->
<ul>
    <li>Elemento A</li>
    <li>Elemento B</li>
</ul>
```

#### Enlaces e imágenes

```html
<a href="https://www.unemi.edu.ec">Ir a UNEMI</a>
<img src="foto.jpg" alt="Descripción de la imagen">
```

> El atributo `alt` en `<img>` es **obligatorio**. Describe la imagen para personas con discapacidad visual y para buscadores.

#### Tablas

```html
<table>
    <thead>
        <tr>
            <th>Nombre</th>
            <th>Edad</th>
            <th>Carrera</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Ana</td>
            <td>20</td>
            <td>Ingeniería</td>
        </tr>
        <tr>
            <td>Luis</td>
            <td>22</td>
            <td>Sistemas</td>
        </tr>
    </tbody>
</table>
```

#### Formularios

```html
<form action="/enviar" method="POST">
    <label for="nombre">Nombre:</label>
    <input type="text" id="nombre" name="nombre" required>

    <label for="email">Email:</label>
    <input type="email" id="email" name="email" required>

    <label for="carrera">Carrera:</label>
    <select id="carrera" name="carrera">
        <option value="ing">Ingeniería</option>
        <option value="sis">Sistemas</option>
    </select>

    <label for="comentarios">Comentarios:</label>
    <textarea id="comentarios" name="comentarios" rows="4"></textarea>

    <button type="submit">Enviar</button>
</form>
```

---

## 3. CSS — Dándole vida visual a la página

CSS (*Cascading Style Sheets*) define **cómo se ve** cada elemento HTML. Sin CSS, la web sería texto negro sobre fondo blanco.

### 3.1 Tres formas de incluir CSS (solo una es correcta)

| Método | Código | ¿Recomendado? |
|--------|--------|:-------------:|
| **Externo** (archivo `.css`) | `<link rel="stylesheet" href="estilos.css">` | ✅ Siempre |
| **Interno** (etiqueta `<style>`) | `<style> p { color: red; } </style>` | ⚠️ Solo prototipos |
| **En línea** (atributo `style`) | `<p style="color: red;">` | ❌ No usar |

> **¿Por qué externo?** Porque separa la estructura (HTML) de la presentación (CSS). Es como el **encapsulamiento** en POO: cada archivo tiene su responsabilidad. Un cambio de colores = modificar **un solo archivo**.

### 3.2 Anatomía de una regla CSS

```css
selector {
    propiedad: valor;     /* ← declaración */
    propiedad2: valor2;
}
```

```
    p    {   color:    red;      }
    ↑         ↑        ↑
 selector  propiedad  valor
 (¿a quién?)  (¿qué?)  (¿cómo?)
```

### 3.3 Selectores — Apuntar al elemento correcto

| Selector | Sintaxis | Apunta a... | Ejemplo |
|----------|----------|-------------|---------|
| **Universal** | `*` | Todo | `* { margin: 0; }` |
| **Etiqueta** | `p` | Todos los `<p>` | `p { color: blue; }` |
| **Clase** | `.nombre` | Elementos con `class="nombre"` | `.titulo { font-size: 24px; }` |
| **ID** | `#nombre` | El elemento con `id="nombre"` | `#header { background: black; }` |
| **Descendiente** | `div p` | `<p>` dentro de `<div>` | `div p { margin: 10px; }` |
| **Hijo directo** | `div > p` | `<p>` hijo inmediato de `<div>` | `div > p { color: green; }` |
| **Combinación** | `h1, h2, h3` | Todos los mencionados | `h1, h2, h3 { font-family: sans-serif; }` |

### 💡 Conexión con POO

> En CSS, una **clase** (`.boton-primario`) es como una clase en Python: define un estilo que se puede **aplicar a muchos elementos**. Un **ID** (`#header`) es como un objeto único: solo uno por página.

### 3.4 Especificidad — ¿Qué estilo gana cuando hay conflicto?

Cuando varias reglas apuntan al mismo elemento, CSS resuelve el conflicto así:

```
Prioridad (de mayor a menor):

  !important        →  Gana siempre (evitar usarlo)
  style=""           →  En línea (1000 puntos)
  #id                →  100 puntos
  .clase             →  10 puntos
  etiqueta           →  1 punto
  *                  →  0 puntos
```

```css
p          { color: blue; }        /* 1 punto */
.intro     { color: green; }       /* 10 puntos ← GANA sobre p */
#parrafo1  { color: red; }         /* 100 puntos ← GANA sobre .intro */
```

### 3.5 Propiedades CSS esenciales

| Categoría | Propiedad | Ejemplo |
|-----------|-----------|---------|
| **Texto** | `color` | `color: #333;` |
| | `font-size` | `font-size: 16px;` |
| | `font-family` | `font-family: Arial, sans-serif;` |
| | `font-weight` | `font-weight: bold;` |
| | `text-align` | `text-align: center;` |
| **Fondo** | `background-color` | `background-color: #f5f5f5;` |
| **Espaciado** | `margin` | `margin: 20px;` (fuera del borde) |
| | `padding` | `padding: 10px;` (dentro del borde) |
| **Borde** | `border` | `border: 1px solid #ccc;` |
| | `border-radius` | `border-radius: 8px;` |
| **Tamaño** | `width` / `height` | `width: 100%; height: 200px;` |
| **Display** | `display` | `display: flex;` / `display: none;` |

### 3.6 El Modelo de Caja (*Box Model*) — El concepto más importante de CSS

**Todo elemento HTML es una caja rectangular.** Si entiende esto, entiende el 80% de CSS.

```
┌─────────────────────────────────────────────┐
│                  MARGIN                      │   ← Espacio FUERA del borde
│   ┌─────────────────────────────────────┐   │
│   │              BORDER                  │   │   ← El borde visible
│   │   ┌─────────────────────────────┐   │   │
│   │   │          PADDING             │   │   │   ← Espacio DENTRO del borde
│   │   │   ┌─────────────────────┐   │   │   │
│   │   │   │     CONTENIDO        │   │   │   │   ← El texto o imagen
│   │   │   └─────────────────────┘   │   │   │
│   │   └─────────────────────────────┘   │   │
│   └─────────────────────────────────────┘   │
└─────────────────────────────────────────────┘
```

```css
.caja {
    width: 300px;
    padding: 20px;
    border: 2px solid black;
    margin: 10px;
    /* Ancho real = 300 + 20*2 + 2*2 + 10*2 = 364px 😱 */

    box-sizing: border-box;  /* Con esto: ancho total = 300px (incluye padding y border) */
}
```

> **Tip profesional:** siempre agregue `* { box-sizing: border-box; }` al inicio de su CSS. Le ahorrará horas de frustración.

### ⚡ Desafío relámpago

> Si un `<div>` tiene `width: 200px`, `padding: 15px`, `border: 3px solid`, y `margin: 10px`, ¿cuántos píxeles ocupa en total **sin** `box-sizing: border-box`?
>
> Haga el cálculo: `200 + 15*2 + 3*2 + 10*2 = ?`

---

## 4. Ejemplo práctico completo — Portafolio de POO

Construyamos una página web real, paso a paso:

### `index.html`

```html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sistema Gestión Académica — UNEMI</title>
    <link rel="stylesheet" href="estilos.css">
</head>
<body>

    <header>
        <h1>Sistema de Gestión Académica</h1>
        <nav>
            <a href="#inicio">Inicio</a>
            <a href="#estudiantes">Estudiantes</a>
            <a href="#inscripcion">Inscripción</a>
        </nav>
    </header>

    <main>
        <section id="inicio">
            <h2>Bienvenidos</h2>
            <p>Sistema desarrollado con <strong>Programación Orientada a Objetos</strong>
               en el período académico Abril-Junio 2026.</p>
        </section>

        <section id="estudiantes">
            <h2>Lista de Estudiantes</h2>
            <table>
                <thead>
                    <tr>
                        <th>Matrícula</th>
                        <th>Nombre</th>
                        <th>Carrera</th>
                        <th>Promedio</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>EST-001</td>
                        <td>Ana García</td>
                        <td>Ingeniería en Software</td>
                        <td>8.5</td>
                    </tr>
                    <tr>
                        <td>EST-002</td>
                        <td>Luis Torres</td>
                        <td>Sistemas</td>
                        <td>7.2</td>
                    </tr>
                    <tr>
                        <td>EST-003</td>
                        <td>María López</td>
                        <td>Computación</td>
                        <td>9.1</td>
                    </tr>
                </tbody>
            </table>
        </section>

        <section id="inscripcion">
            <h2>Formulario de Inscripción</h2>
            <form>
                <label for="nombre">Nombre completo:</label>
                <input type="text" id="nombre" name="nombre" required>

                <label for="email">Correo institucional:</label>
                <input type="email" id="email" name="email" required>

                <label for="carrera">Carrera:</label>
                <select id="carrera" name="carrera">
                    <option value="">Seleccione...</option>
                    <option value="software">Ingeniería en Software</option>
                    <option value="sistemas">Sistemas de Información</option>
                    <option value="computacion">Ciencias de la Computación</option>
                </select>

                <label for="observaciones">Observaciones:</label>
                <textarea id="observaciones" name="observaciones" rows="3"></textarea>

                <button type="submit">Inscribirse</button>
            </form>
        </section>
    </main>

    <footer>
        <p>&copy; 2026 — UNEMI — Programación Orientada a Objetos</p>
    </footer>

</body>
</html>
```

### `estilos.css`

```css
/* ===== RESET Y BASE ===== */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Segoe UI', Arial, sans-serif;
    line-height: 1.6;
    color: #333;
    background-color: #f8f9fa;
}

/* ===== HEADER ===== */
header {
    background-color: #2c3e50;
    color: white;
    padding: 20px;
    text-align: center;
}

header h1 {
    margin-bottom: 10px;
}

nav a {
    color: #ecf0f1;
    text-decoration: none;
    margin: 0 15px;
    font-weight: bold;
}

nav a:hover {
    color: #3498db;
    text-decoration: underline;
}

/* ===== CONTENIDO PRINCIPAL ===== */
main {
    max-width: 900px;
    margin: 30px auto;     /* centrar horizontalmente */
    padding: 0 20px;
}

section {
    background: white;
    border-radius: 8px;
    padding: 25px;
    margin-bottom: 20px;
    border: 1px solid #ddd;
}

section h2 {
    color: #2c3e50;
    margin-bottom: 15px;
    border-bottom: 2px solid #3498db;
    padding-bottom: 5px;
}

/* ===== TABLA ===== */
table {
    width: 100%;
    border-collapse: collapse;
}

th, td {
    padding: 12px;
    text-align: left;
    border-bottom: 1px solid #ddd;
}

th {
    background-color: #3498db;
    color: white;
}

tr:hover {
    background-color: #f1f1f1;
}

/* ===== FORMULARIO ===== */
form {
    display: flex;
    flex-direction: column;
    gap: 10px;
}

input, textarea, select {
    padding: 10px;
    border: 1px solid #ccc;
    border-radius: 4px;
    font-size: 14px;
}

button {
    padding: 12px;
    background-color: #3498db;
    color: white;
    border: none;
    border-radius: 4px;
    cursor: pointer;
    font-size: 16px;
}

button:hover {
    background-color: #2980b9;
}

/* ===== FOOTER ===== */
footer {
    text-align: center;
    padding: 20px;
    background-color: #2c3e50;
    color: #ecf0f1;
    margin-top: 40px;
}
```

### 🧠 Identifique en el ejemplo

> 1. ¿Cuántas etiquetas **semánticas** se usaron? Nómbrelas.
> 2. ¿Cuántos **selectores** diferentes hay en el CSS? Clasifíquelos (etiqueta, clase, ID, etc.)
> 3. ¿Dónde se aplica el **modelo de caja** visualmente?
> 4. ¿Qué pasaría si quitamos `box-sizing: border-box`?

---

## 5. ¿Cómo se conecta todo con la POO?

Esta es la pregunta más importante de la clase. No estamos aprendiendo web "porque sí":

| Concepto Web | Concepto POO | Conexión |
|-------------|-------------|----------|
| Etiqueta HTML (`<p>`, `<div>`) | Clase | Ambos definen una **estructura/plantilla** |
| Elemento en la página | Objeto | Cada `<p>` renderizado es una **instancia** |
| Atributos HTML (`id`, `class`, `href`) | Atributos de un objeto | Propiedades que **describen** al elemento |
| CSS (estilos) | Estado del objeto | Definen **cómo se ve** (su estado visual) |
| Archivo HTML separado del CSS | Encapsulamiento | Cada archivo tiene **su responsabilidad** |
| `<header>`, `<main>`, `<footer>` | Abstracción | Nombres que comunican **qué es**, no solo cómo se ve |
| Herencia CSS (`body → p`) | Herencia | Los hijos **heredan** estilos del padre |

> **En frameworks modernos como React, Angular o Vue**, las páginas web se construyen **literalmente** con clases y objetos. Cada componente visual es una clase. Cada botón renderizado es un objeto. Lo que aprenden hoy es la base sobre la que se construye todo.

### 💡 El puente hacia el futuro

```
SEMANA 2: Construimos clases en Python
    class Estudiante:
        def __init__(self, nombre, matricula, carrera):
            ...

SEMANA 3 (HOY): Construimos la interfaz visual
    <table>
        <tr><td>Ana</td><td>EST-001</td><td>Software</td></tr>
    </table>

FUTURO: Los datos de la clase Python se muestran en la tabla HTML
    → Eso es una aplicación web completa
```

---

## Actividad de cierre

### Práctica guiada (individual, 30 min)

Cree una página web para un **Sistema de Biblioteca Universitaria** que contenga:

1. **Estructura semántica completa**: `header`, `nav`, `main` (con `section`), `footer`
2. **Una tabla** con al menos 5 libros (título, autor, género, disponible sí/no)
3. **Un formulario** de préstamo con: nombre del estudiante, matrícula, libro (select), fecha de devolución
4. **Un archivo CSS externo** con al menos 6 selectores diferentes
5. **Aplicar correctamente** el modelo de caja (margin, padding, border)

### Para pensar (grupal, 10 min)

> Si tuvieran que representar cada fila de la tabla como un **objeto Python**, ¿qué clase crearían? ¿Qué atributos tendría? ¿Qué métodos?
>
> Hint: piensen en una clase `Libro` con un método `esta_disponible()`.

---

## Próxima semana

Hasta ahora tenemos: los **conceptos** de POO (semana 1), las **clases** escritas en Python (semana 2), y la **interfaz visual** (semana 3). Pero antes de construir un sistema completo, necesitamos aprender a **diseñarlo en papel**.

La próxima clase aprenderemos **Diagramas de Clases UML** — el "plano arquitectónico" del software. Antes de escribir una sola línea de código, dibujaremos las clases, sus relaciones y su estructura.

---

## Bibliografía

- Aubry, C.; Van Lancker, L. (2017). *HTML5 y CSS3, Domine los Estándares de la Creación de Sitios Web*. ENI.
- MDN Web Docs. *HTML Elements Reference*. [developer.mozilla.org/es/docs/Web/HTML/Element](https://developer.mozilla.org/es/docs/Web/HTML/Element)
- MDN Web Docs. *CSS Reference*. [developer.mozilla.org/es/docs/Web/CSS/Reference](https://developer.mozilla.org/es/docs/Web/CSS/Reference)
- MDN Web Docs. *Box Model*. [developer.mozilla.org/es/docs/Web/CSS/CSS_box_model](https://developer.mozilla.org/es/docs/Web/CSS/CSS_box_model)
