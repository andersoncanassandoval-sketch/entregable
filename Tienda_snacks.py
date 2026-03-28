
productos = {
    "papas": 2500,
    "gaseosa": 3000,
    "galletas": 1800,
    "chocolate": 2200,
    "jugo": 2800
}


carrito = []


def ver_productos():
    print("\n--- PRODUCTOS DISPONIBLES ---")
    for producto, precio in productos.items():
        print(f"{producto.capitalize()} - ${precio}")
    print()


def agregar_al_carrito():
    producto = input("Ingrese el nombre del producto: ").lower()
    
    if producto in productos:
        carrito.append(producto)
        print(f"{producto.capitalize()} agregado al carrito.\n")
    else:
        print("Producto no existe.\n")


def ver_carrito():
    if not carrito:
        print(" El carrito está vacío.\n")
        return
    
    print("\n--- CARRITO DE COMPRAS ---")
    total = 0
    
    for producto in carrito:
        precio = productos[producto]
        print(f"{producto.capitalize()} - ${precio}")
        total += precio
    
    print(f"Total: ${total}\n")


def pagar():
    if not carrito:
        print("No tienes productos para pagar.\n")
        return
    
    total = 0
    for producto in carrito:
        total += productos[producto]
    
    print(f"\n Total a pagar: ${total}")
    print("Gracias por tu compra ")
    carrito.clear()


while True:
    print("TIENDA DE SNACKS ")
    print("1. Ver productos")
    print("2. Agregar producto al carrito")
    print("3. Ver carrito")
    print("4. Pagar y salir")
    print("0. Salir sin comprar")
    
    