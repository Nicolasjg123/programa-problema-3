# Nombre del estudiante: Nicolas Alejandro Jimenez Giraldo 
# Grupo: 213022A_2204
# Programa: Escuela de Ciencias Básicas, Tecnología e Ingeniería Fundamentos de programación 
# Código Fuente: autoría propia


inventario = [
    [101,"Atun",10,10],
    [102,"Arroz",27,20],
    [103,"Aceite",14, 40],
    [104,"Harina",6,10],
    [105,"Maiz",30,24]
]

print("///INVENTARIO///")
print("-"*53)
print(f"{'CODIGO':<12} | {'ARTICULO':^8} | {'STOCK ACTUAL':^12} | {'STOCK MINIMO':^12}")

for codigo, articulo, stock_actual, stock_minimo in inventario:
    print(f"{codigo:<12} | {articulo:^8} | {stock_actual:^12} | {stock_minimo:^12}")


def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else: 
        return 0

def cantidad_a_pedir():
    print("\n"*1)
    print("///LISTA DE PEDIDOS///")
    print("-"*42)
    print(f"{'CODIGO':<12} | {'ARTICULO':^8} | {'CANTIDAD A PEDIR':^12}")
    for codigo, articulo, stock_actual, stock_minimo in inventario:
        unidades_a_pedir = calcular_pedido(stock_actual,stock_minimo)
        print(f"{codigo:<12} | {articulo:^8} | {unidades_a_pedir:^12}")
        

cantidad_a_pedir()