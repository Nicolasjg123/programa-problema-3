

inventario = [
    [101,"Atun",10,10],
    [102,"Arroz",6,20],
    [103,"Aceite",39, 40],
    [104,"Harina",2,10],
    [105,"Maiz",5,24]
]

print("///INVENTARIO///")
print("-"*53)
print(f"{'CODIGO':<12} | {'ARTICULO':^8} | {'STOCK ACTUAL':^12} | {'STOCK MINIMO':^12}")

for codigo, nombre, stock_actual, stock_minimo in inventario:
    print(f"{codigo:<12} | {nombre:^8} | {stock_actual:^12} | {stock_minimo:^12}")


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
    for codigo, nombre, stock_actual, stock_minimo in inventario:
        unidades_a_pedir = calcular_pedido(stock_actual,stock_minimo)
        print(f"{codigo:<12} | {nombre:^8} | {unidades_a_pedir:^12}")
        

cantidad_a_pedir()