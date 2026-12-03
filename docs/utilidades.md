# Utilidades

Funciones pequeñas y sin dependencias, agrupadas en un módulo cada una bajo `app/utilidades/`.

| Módulo | Qué hace |
|---|---|
| `recorte` | Recorta un texto a una longitud y añade un sufijo. |
| `slug` | Convierte un título en una dirección simple, sin tildes. |
| `camel` | Convierte `mi_variable` en `miVariable`. |
| `contar` | Cuenta las palabras de un texto. |
| `palindromo` | Dice si un texto se lee igual al revés, sin importar espacios ni mayúsculas. |
| `titulo` | Pone en mayúscula la primera letra de cada palabra. |
| `invertir` | Invierte una cadena. |
| `iniciales` | Devuelve las iniciales de un nombre completo: `José Ramón Palanco` → `J. R. P.` |
| `acentos` | Quita los acentos de un texto. |
| `clamp` | Deja un valor dentro de un intervalo. |
| `porcentaje` | Devuelve la parte como porcentaje del total. |
| `redondear` | Redondea al múltiplo de `paso` más cercano. |
| `primos` | Dice si un número es primo. |
| `mediana` | Devuelve la mediana de una lista de números. |
| `fibonacci` | Devuelve los primeros `n` términos de la sucesión de Fibonacci. |
| `romanos` | Convierte un número entero positivo en numeración romana. |
| `pares` | Dice si un número es par. |
| `unicos` | Quita los repetidos conservando el orden. |
| `aplanar` | Convierte una lista de listas en una sola lista. |
| `trozos` | Parte una lista en trozos del tamaño dado. |
| `agrupar` | Agrupa los valores por el resultado de `clave`. |
| `conjuntos` | Elementos que están en las dos listas, sin repetidos. |
| `diferencia` | Los que están en `a` y no en `b`. |
| `particion` | Parte una lista en los que cumplen y los que no. |
| `extremos` | El primer elemento de una lista, o `por_defecto` si está vacía. |
| `numeros_texto` | Dice si un texto representa un entero. |
| `correo` | Comprueba la forma de una dirección de correo. |
| `telefono` | Comprueba la forma de un número de teléfono. |
| `longitud` | Dice si la longitud de un texto está entre dos valores. |
| `fecha_iso` | Comprueba que un texto sea una fecha ISO válida. |
| `bytes` | Escribe un tamaño en bytes con la unidad más corta. |
| `miles` | Escribe un número con separador de miles. |
| `tanteo` | Escribe una proporción como porcentaje: 0.256 → `25,6 %`. |
| `duracion` | Escribe una duración: 3723 → `1 h 2 min 3 s`. |
| `sumar_dias` | Suma días a una fecha. |
| `rango` | Lista de fechas desde `inicio` hasta `fin`, ambos incluidos. |
| `fin_de_semana` | Dice si una fecha cae en sábado o domingo. |
| `mes` | Nombre del mes de una fecha. |
| `dia` | Deja una fecha sin hora. |
| `repeticiones` | Cuenta cuántas veces aparece cada valor. |

Los datos de ejemplo de `datos/ejemplos.json` sirven para las pruebas y para probar la app sin
conexión.
