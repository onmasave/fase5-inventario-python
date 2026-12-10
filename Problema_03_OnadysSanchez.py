# Nombre del estudiante: ONADYS MARGOTH SÁNCHEZ VEGA
# Grupo: 213022_945
# Programa: Ingeniería en Inteligencia Artificial y Ciencia de Datos
# Código Fuente: autoría propia

"""
Módulo de gestión y reabastecimiento de inventario (Problema 3 - Fase 5).
Procesa una matriz bidimensional de productos para identificar artículos
por debajo del stock mínimo y calcular la cantidad exacta a solicitar.
"""

# Matriz con los datos del inventario
# Formato por fila: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
inventario = [
    ["ART-01", "Teclado Mecánico", 8, 15],
    ["ART-02", "Mouse Inalámbrico", 20, 20],
    ["ART-03", "Monitor 24 Pulgadas", 4, 10],
    ["ART-04", "Cable HDMI 2m", 35, 25],
    ["ART-05", "Diadema USB", 3, 12],
    ["ART-06", "Base Refrigerante", 10, 10]
]


def calcular_pedido(stock_actual, stock_minimo):
    """
    Calcula cuántas unidades exactas hay que pedir de un artículo.
    Si el stock actual es menor que el mínimo, devuelve la diferencia.
    Si es mayor o igual, devuelve 0.
    """
    # Validamos si las existencias están por debajo del mínimo permitido
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
        return cantidad_pedir
    else:
        # No hace falta pedir unidades
        return 0


def mostrar_reporte(matriz_inventario):
    """
    Recorre toda la matriz de inventario fila por fila y muestra
    en pantalla el nombre del artículo junto con la cantidad a pedir.
    """
    print("\n========================================================")
    print("       REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("========================================================")
    print(f"{'ARTÍCULO':<24} | {'CANTIDAD A PEDIR':>18}")
    print("-" * 56)

    # Recorremos cada fila (item) dentro de la matriz
    for item in matriz_inventario:
        codigo = item[0]         # Columna 0: Código del artículo
        nombre = item[1]         # Columna 1: Nombre del artículo
        stock_actual = item[2]   # Columna 2: Stock actual disponible
        stock_minimo = item[3]   # Columna 3: Stock mínimo requerido

        # Llamamos a la función para saber cuánto pedir de este producto
        unidades_pedir = calcular_pedido(stock_actual, stock_minimo)

        # Imprimimos el resultado alineado
        print(f"{nombre:<24} | {unidades_pedir:>10} unidades")

    print("========================================================\n")


# Bloque principal de ejecución
if __name__ == "__main__":
    mostrar_reporte(inventario)
