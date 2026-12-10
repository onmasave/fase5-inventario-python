inventario = [
    ["ART-01", "Teclado Mecánico", 8, 15],
    ["ART-02", "Mouse Inalámbrico", 20, 20],
    ["ART-03", "Monitor 24 Pulgadas", 4, 10],
    ["ART-04", "Cable HDMI 2m", 35, 25],
    ["ART-05", "Diadema USB", 3, 12]
]

def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

def mostrar_reporte(matriz_inventario):
    for item in matriz_inventario:
        nombre = item[1]
        unidades_pedir = calcular_pedido(item[2], item[3])
        print(f"{nombre} | {unidades_pedir} unidades")

mostrar_reporte(inventario)
