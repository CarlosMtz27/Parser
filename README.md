# Traductor de Pseudocódigo a C

Este proyecto es un compilador desarrollado en Python que traduce un lenguaje de pseudocódigo estructurado en español a código fuente en lenguaje C.

## Descripción

El sistema realiza un análisis léxico y sintáctico de un archivo de texto de entrada. Utiliza un método de descenso recursivo para interpretar las reglas gramaticales y, simultáneamente, generar el código C correspondiente.

## Estructura del Proyecto

*   **`Parser.py`**: El núcleo del traductor. Contiene la lógica gramatical (reglas para `Proceso`, `Si`, `Mientras`, etc.) y la clase `TRADUCCION` encargada de escribir el archivo `codigo.c`.
*   **`AnalizadorLexico.py`**: Se encarga de leer el archivo fuente y convertir el texto en una secuencia de tokens (identificadores, palabras reservadas, operadores).
*   **Archivos de Definición** (Dependencias): `TipoToken.py`, `SubTipoToken.py`, `Token.py`.

## Características del Lenguaje

El traductor soporta las siguientes construcciones:

*   **Tipos de Datos**: `Entero`, `Real`, `Logico`, `Caracter`.
*   **Estructura Principal**: Bloques `Proceso ... FinProceso`.
*   **Entrada/Salida**:
    *   `Leer` -> Traducido a `scanf` en C.
    *   `Escribir` -> Traducido a `printf` en C.
*   **Control de Flujo**:
    *   Condicionales: `Si ... Entonces ... Sino ... FinSi`.
    *   Ciclos: `Mientras ... Hacer ... FinMientras`, `Para ... Hasta ... FinPara`.
*   **Funciones**: Definición de funciones con parámetros y retorno.

## Requisitos

*   Python 3.x

## Instrucciones de Uso

1.  **Preparar el código fuente**: Crea o edita el archivo `programa2.txt` en el directorio del parser con tu código en pseudocódigo.
    *(Nota: El nombre del archivo de entrada está definido actualmente en `Parser.py`)*.

2.  **Ejecutar el traductor**:
    ```bash
    python Parser.py
    ```

3.  **Compilar el resultado**:
    Si la traducción es exitosa, se generará un archivo `codigo.c`. Puedes compilarlo con GCC u otro compilador de C:
    ```bash
    gcc codigo.c -o programa
    ./programa
    ```

## Ejemplo de Código

**Entrada (Pseudocódigo):**
```text
Proceso HolaMundo
    Entero x
    Escribir "Introduce un numero: "
    Leer x
    Escribir "El numero es: ", x
FinProceso
```