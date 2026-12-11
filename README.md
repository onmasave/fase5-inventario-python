## Pseudocódigo del Algoritmo
Este es el pseudocódigo base utilizado para resolver el problema de inventario antes de pasarlo a Python:
```text
// =========================================================================
// Materia: Programación de Computadores (213022)
// Actividad: Fase 5 - Evaluación Final POA (Problema 3: Inventario)
// Estudiante: Onadys Sánchez
// Descripción: Algoritmo que recorre una matriz de productos y calcula 
//              cuántas unidades faltan para cumplir con el stock mínimo.
// =========================================================================

Algoritmo GestionInventarioFase5
    // Función que recibe el stock actual y el mínimo para calcular el pedido
    Funcion calcular_pedido(stock_actual: Entero, stock_minimo: Entero) : Entero
        Definir faltante Como Entero
        // Si lo que hay en bodega es menor al mínimo, calculamos la diferencia
        Si stock_actual < stock_minimo Entonces
            faltante <- stock_minimo - stock_actual
        Sino
            // Si hay suficiente o sobra stock, no se pide nada
            faltante <- 0
        FinSi
        Retornar faltante
    FinFuncion
    // Procedimiento principal donde se almacenan los datos y se muestra el reporte
    Proceso Principal
        // Declaración de variables
        Definir inventario Como Matriz
        Definir i, actual, minimo, pedir Como Entero
        Definir cod, nom Como Cadena
        // Matriz inicial con 6 productos [Código, Nombre, Stock actual, Stock mínimo]
        inventario <- [
            ["ART-01", "Teclado Mecánico", 8, 15],
            ["ART-02", "Mouse Inalámbrico", 20, 20],
            ["ART-03", "Monitor 24 Pulgadas", 4, 10],
            ["ART-04", "Cable HDMI 2m", 35, 25],
            ["ART-05", "Diadema USB", 3, 12],
            ["ART-06", "Base Refrigerante", 10, 10]
        ]
        Escribir "=== REPORTE DE REABASTECIMIENTO DE INVENTARIO ==="
        // Ciclo para recorrer cada fila de la matriz desde la posición 0 hasta la 5
        Para i <- 0 Hasta Longitud(inventario) - 1 Hacer
            // Extraemos los datos de cada columna del producto actual
            cod <- inventario[i][0]
            nom <- inventario[i][1]
            actual <- inventario[i][2]
            minimo <- inventario[i][3]
            // Llamamos a la función para saber cuánto pedir de este artículo
            pedir <- calcular_pedido(actual, minimo)
            // Mostramos el resultado en pantalla
            Escribir "Artículo: ", nom, " | Cantidad a pedir: ", pedir
        FinPara
    FinProceso

FinAlgoritmo
```
