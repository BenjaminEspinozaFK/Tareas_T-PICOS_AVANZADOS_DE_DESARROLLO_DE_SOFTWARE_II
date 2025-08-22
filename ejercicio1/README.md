# Taller en Grupo: Identificar y Refactorizar Violaciones a SOLID

## Objetivo
Identificar qué principios SOLID se violan en cada escenario y refactorizar el código aplicándolos.

---

## Escenario 1 — SRP (Responsabilidad Única)

### ¿Por qué viola SRP?
La clase `ReportManager` realiza varias tareas: obtiene datos, los formatea, los guarda en un archivo y los imprime. Esto viola el principio de responsabilidad única porque la clase tiene múltiples motivos de cambio: si cambia la fuente de datos, el formato o la forma de salida, la clase debe modificarse.

### Refactorización
Se separan las responsabilidades en clases independientes:
- **DataSource**: obtiene los datos.
- **Formatter**: da formato a los datos.
- **Output**: maneja la salida (archivo, consola).
- **Servicio**: orquesta el proceso.

---

## Escenario 2 — OCP (Abierto/Cerrado)

### ¿Por qué viola OCP?
`PaymentProcessor` debe modificarse cada vez que se agrega un nuevo tipo de pago. No está abierto a extensión, solo a modificación, lo que dificulta el mantenimiento y la escalabilidad.

### Refactorización
Se usa polimorfismo: se define una interfaz `PaymentMethod` y se crean implementaciones para cada tipo de pago. Así, se pueden agregar nuevos métodos de pago sin modificar el procesador.

---

## Escenario 3 — LSP (Sustitución de Liskov)

### ¿Por qué viola LSP?
`Square` hereda de `Rectangle`, pero no cumple el contrato: cambiar ancho o alto en `Square` afecta ambos lados, lo que rompe la expectativa de los clientes. Esto puede causar resultados inesperados y errores.

### Refactorización
Se define una abstracción `Shape` y se crean clases independientes para `Rectangle` y `Square`, evitando la herencia inapropiada.

---

## Escenario 4 — ISP (Segregación de Interfaces)

### ¿Por qué viola ISP?
La interfaz `Worker` obliga a todas las implementaciones a definir métodos que pueden no tener sentido (por ejemplo, un robot no come). Esto fuerza implementaciones absurdas o excepciones.

### Refactorización
Se dividen los contratos en interfaces más pequeñas: `Workable`, `Eatable`, `Attendee`, y cada clase implementa solo lo necesario.

---

## Escenario 5 — DIP (Inversión de Dependencias)

### ¿Por qué viola DIP?
`OrderService` depende directamente de una implementación concreta (`EmailSender`). Esto dificulta pruebas y cambios, por ejemplo, si se quiere enviar notificaciones por SMS o Push, habría que modificar la clase.

### Refactorización
Se define una abstracción `Notifier` y se inyecta la implementación por el constructor, facilitando pruebas y cambios de tecnología.

---

**Integrantes:**
- [Nombres del grupo aquí]

**Explicaciones y código refactorizado en archivos correspondientes.**
