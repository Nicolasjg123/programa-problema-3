

inventario = [
    [101,"Atun",10,10],
    [102,"Arroz",6,20],
    [103,"Aceite",39, 40],
    [104,"Harina",2,10],
    [105,"Maiz",5,24]
]


print(f"{'CODIGO':<12} | {'ARTICULO':^6} | {'STOCK ACTUAL':^6} | {'STOCK MINIMO':<12}")

for fila in inventario:
    print(f"{fila[0]:<12} | {fila[1]:^8} | {fila[2]:^12} | {fila[3]:^12}")

def cantidad_a_pedir():
    print("\n"*1)
    print("///LISTA DE PEDIDOS///")
    print("-"*42)
    print(f"{'CODIGO':<12} | {'ARTICULO':^6} | {'CANTIDAD A PEDIR':<12}")
    for fila in inventario:
        if fila[2]<fila[3]:
            print(f"{fila[0]:<12} | {fila[1]:^8} | {fila[3] - fila[2]:^12}")
        
        if fila[2] >= fila[3]:
            print(f"{fila[0]:<12} | {fila[1]:^8} | {0:^12}")
            
cantidad_a_pedir()