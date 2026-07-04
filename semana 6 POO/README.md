# Sistema Restaurante - Programacion Orientada a Objetos

## Nombre del estudiante

Emyli Dayanna Moran Cruz

---

## Descripcion del sistema

Este proyecto consiste en un sistema de restaurante desarrollado en Python utilizando Programacion Orientada a Objetos (POO). El programa permite registrar platillos y bebidas, almacenarlos en una lista y mostrar la informacion de cada producto mediante un menu interactivo.

---

## Estructura del proyecto

```text
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── platillo.py
│   └── bebida.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
└── main.py

README.md
```

---

## Relacion de herencia aplicada

Se implemento una clase padre llamada **Producto**, que contiene los atributos y metodos comunes para todos los productos del restaurante. A partir de esta clase se crearon las clases hijas **Platillo** y **Bebida**, las cuales heredan las caracteristicas de la clase padre mediante el uso de `super()` y agregan atributos especificos.

---

## Atributo encapsulado

Se aplico encapsulacion al atributo **__precio** dentro de la clase **Producto**. Para acceder y modificar este atributo se utilizaron los metodos **obtener_precio()** y **cambiar_precio()**, validando que el nuevo precio sea mayor que cero antes de realizar el cambio.

---

## Metodo utilizado para demostrar polimorfismo

El polimorfismo se demuestra mediante el metodo **mostrar_informacion()**, el cual fue sobrescrito en las clases **Platillo** y **Bebida**. Al recorrer la lista de productos en la clase **Restaurante**, el mismo metodo genera informacion diferente segun el tipo de objeto.

---

## Reflexion

La Programacion Orientada a Objetos facilita la organizacion del codigo y promueve la reutilizacion mediante la herencia. Ademas, la encapsulacion protege la informacion importante y el polimorfismo permite que diferentes objetos respondan de manera distinta utilizando el mismo metodo. Estos principios hacen que los programas sean mas ordenados, reutilizables y faciles de mantener.

---

## Conclusión

El sistema permite la expansion del menu dinamicamente sin modificar el codigo base, lo que demuestra flexibilidad y buena aplicacion de Programacion Orientada a Objetos.