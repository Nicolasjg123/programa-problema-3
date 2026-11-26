

inventario = [
    [101,"Atun",20,10],
    [102,"Arroz",6,20],
    [103,"Aceite",40, 40],
    [104,"Harina",30,10]
]


print(f"{'CODIGO':<12} | {'ARTICULO':^6} | {'STOCK ACTUAL':^6} | {'STOCK MINIMO':<12}")

for fila in inventario:
    print(f"{fila[0]:<12} | {fila[1]:^8} | {fila[2]:^12} | {fila[3]:^12}")