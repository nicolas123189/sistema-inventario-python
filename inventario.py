# Matriz del inventario
inventario = [
    [101, "Cuadernos", 5, 10],
    [102, "Lapices", 20, 15],
    [103, "Borradores", 3, 8],
    [104, "Marcadores", 12, 12],
    [105, "Reglas", 1, 5]
]

# Funcion para calcular pedido
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


print("LISTA DE PEDIDOS")
print("-------------------------")

# Recorrer matriz
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    pedido = calcular_pedido(stock_actual, stock_minimo)

    print("Articulo:", nombre)
    print("Cantidad a pedir:", pedido)
    print("-------------------------")
