Python 3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
# Nombre del estudiante: Kevin David Álvarez Pantoja
# Grupo: 213022_572
# Programa: Ingeniería de Sistemas
# Código Fuente: autoría propia

# Matriz de inventario: [Código, Nombre, Stock actual, Stock mínimo requerido]
INVENTARIO = [
    ["ART-01", "Teclado Mecánico", 8, 15],
    ["ART-02", "Mouse Inalámbrico", 25, 20],
    ["ART-03", "Monitor 24 pulgadas", 4, 10],
    ["ART-04", "Cable HDMI 2m", 30, 30],
    ["ART-05", "Memoria USB 64GB", 12, 25]
]
... 
... 
... def calcular_reabastecimiento(stock_actual, stock_minimo):
...     """
...     Determina la cantidad exacta a pedir de un artículo comparando
...     su stock actual contra el stock mínimo requerido.
...     """
...     if stock_actual < stock_minimo:
...         return stock_minimo - stock_actual
...     else:
...         return 0
... 
... 
... def generar_reporte_inventario(matriz_inventario):
...     """
...     Recorre la matriz de inventario, calcula el pedido necesario para cada
...     artículo y muestra los resultados en pantalla.
...     """
...     print("=" * 60)
...     print("REPORTE DE REABASTECIMIENTO DE INVENTARIO")
...     print("=" * 60)
... 
...     for articulo in matriz_inventario:
...         codigo = articulo[0]
...         nombre = articulo[1]
...         stock_actual = articulo[2]
...         stock_minimo = articulo[3]
... 
...         cantidad_pedir = calcular_reabastecimiento(stock_actual, stock_minimo)
... 
...         print(
...             f"[{codigo}] {nombre:<20} | Actual: {stock_actual:>2} | "
...             f"Mínimo: {stock_minimo:>2} | Pedir: {cantidad_pedir:>2} uds."
...         )
... 
...     print("=" * 60)
... 
... 
... if __name__ == "__main__":
