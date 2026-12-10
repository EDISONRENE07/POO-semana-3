# Sistema de gestión de mascotas

**Nombre completo del estudiante:** [Edison Rene Angulo Montufar]

## Descripción del trabajo

Este trabajo desarrolla un pequeño sistema de gestión de mascotas en Python mediante dos enfoques de programación: programación tradicional y programación orientada a objetos (POO).

Los dos programas permiten registrar y mostrar los datos básicos de una mascota: nombre, especie y edad. La información se ingresa desde el teclado.

## 1. Programa de programación tradicional

**Carpeta:** `programacion_tradicional`  
**Archivo:** `tradicional.py`

Este programa utiliza variables y funciones. La función `registrar_mascota()` solicita los datos al usuario y los devuelve para que la función `mostrar_informacion()` pueda presentarlos de forma ordenada.

En esta solución no se define ninguna clase ni se crean instancias de clases propias.

### Ejecución

Desde una terminal ubicada en la carpeta principal del proyecto, ejecutar:

```bash
python programacion_tradicional/tradicional.py
```

## 2. Programa de programación orientada a objetos

**Carpeta:** `programacion_poo`  
**Archivos:** `main.py` y `mascota.py`

En `mascota.py` se define la clase `Mascota`, que contiene los atributos `nombre`, `especie` y `edad`, además de los métodos `mostrar_informacion()` y `hacer_sonido()`.

En `main.py` se solicitan los datos por teclado y se crean dos objetos de la clase `Mascota`. Luego se ejecutan los métodos para mostrar la información y un sonido de ejemplo según la especie.

### Elementos de POO utilizados

- **Clase:** `Mascota`, que funciona como modelo para representar una mascota.
- **Objetos:** `mascota1` y `mascota2`, creados a partir de la clase.
- **Atributos:** `nombre`, `especie` y `edad`, que guardan los datos de cada mascota.
- **Métodos:** `mostrar_informacion()` y `hacer_sonido()`, que representan acciones que pueden realizar los objetos.
- **Abstracción:** la clase reúne los datos y comportamientos esenciales de una mascota, sin mostrar detalles innecesarios de su funcionamiento.

### Ejecución

Desde una terminal ubicada en la carpeta principal del proyecto, ejecutar:

```bash
python programacion_poo/main.py
```

## Reflexión: diferencias entre los dos enfoques

Al realizar los dos programas comprendí que la programación tradicional permite resolver el problema mediante variables y funciones. Es un enfoque sencillo y directo cuando se trabaja con una cantidad pequeña de datos y operaciones.

En cambio, la programación orientada a objetos organiza la información y las acciones dentro de una clase. Cada objeto creado a partir de esa clase tiene sus propios atributos y puede utilizar sus métodos. Esto facilita la organización, reutilización y ampliación del código cuando el programa crece.

En conclusión, ambos enfoques permiten resolver el mismo problema, pero la POO ofrece una estructura más ordenada para representar elementos del mundo real, como las mascotas, y administrar varios registros.

## Estructura de carpetas

```text
sistema_gestion_mascotas/
├── README.md
├── programacion_tradicional/
│   └── tradicional.py
└── programacion_poo/
    ├── main.py
    └── mascota.py
```
