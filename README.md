# Software FJ

Software FJ es un sistema integral orientado a objetos para gestionar clientes, servicios y reservas de una empresa de tecnología.

Autor: Cesar Isaac Quintero Egea

## Descripción

La aplicación permite:
- Registrar clientes con validaciones de datos.
- Crear servicios de reserva de salas, alquiler de equipos y asesorías especializadas.
- Registrar reservas y cancelarlas.
- Visualizar estadísticas y registros de eventos.

## Estructura del proyecto

- cliente.py: define la jerarquía de personas y clientes.
- servicio.py: contiene la clase abstracta Servicio y sus clases hijas.
- reserva.py: representa las reservas con estado y costo.
- sistema.py: contiene toda la lógica de negocio en memoria.
- excepciones.py: define excepciones personalizadas.
- logger.py: registra eventos y errores en logs.txt.
- interfaz.py: implementa la interfaz gráfica con Tkinter.
- main.py: punto de entrada de la aplicación.

## POO utilizada

- Abstracción mediante clases abstractas Persona y Servicio.
- Herencia entre Cliente y Persona, y entre los servicios y Servicio.
- Polimorfismo en los métodos calcular_costo(), descripcion() y validar().
- Encapsulamiento con atributos privados y propiedades.

## Excepciones

El sistema utiliza excepciones personalizadas para controlar errores de negocio y registrar cada incidente en logs.txt.

## Cómo ejecutar

1. Asegúrate de tener Python 3 instalado.
2. Abre la carpeta del proyecto en Visual Studio Code.
3. Ejecuta:
   python main.py
