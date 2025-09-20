"""
    Program: Inentario
    Description:
    1. Crear una lista de diccionarios para almacenar productos.
    2. Cada diccionario debe contener las claves: "name", "quantity", "price".
    3. Agregar al menos 5 productos a la lista.
    4. Implementar un filtro para encontrar productos segun el nombre o precio (mayor o menor a un valor dado).
    5. Imprimir los productos que cumplen con el criterio de busqueda.
    
"""

productos = [   
    {
        "name": "Pc gamer",
        "quantity": 8,
        "price": 1000.00   
    },
    {
        "name": "Laptop gamer",
        "quantity": 10,
        "price": 799.99   
    },
    {
        "name": "Mouse gamer",
        "quantity": 7,
        "price": 399.99   
    },
    {
        "name": "Mousepad gamer",
        "quantity": 12,
        "price": 129.99   
    },
    {
        "name": "Headset gamer",
        "quantity": 14,
        "price": 269.99   
    },
    {
        "name": "Monitor gamer",
        "quantity": 7,
        "price": 899.99   
    },        
]


print (
    
"""
Filtro:
(1) Por nombre
(2) Mayor a precio
(3) Menor a precio

"""    
   
)

pregunta = input("Respuesta: ")
res = True 

match pregunta:
    case '1':
        while res:
            nombre = input("Ingresa el nombre: ")
            confirmacion = input(f"Ingresaste el {nombre}, es correcto? (S,N)")
            if confirmacion == 'S' or confirmacion == 's':
                encontrado = False
                for producto in productos:
                    if producto['name'].lower() == nombre.lower():
                        print(f"Producto encontrado: {producto}")
                        encontrado = True
                        break
                if not encontrado:
                    print("Producto no encontrado")
                res = False
            print(f"Filtro por nombre {nombre} seleccionado")
    case '2':
        precio = input("Ingresa el precio: ")
        try:
            precio = float(precio)
            print(f"Filtro mayor a {precio}")
            for producto in productos:
                if producto['price'] > precio:
                    print(producto)
        except ValueError:
            print("Precio inválido")
    case '3':
        precio = input("Ingresa el precio: ")
        try:
            precio = float(precio)
            print(f"Filtro menor a {precio}")
            for producto in productos:
                if producto['price'] < precio:
                    print(producto)
        except ValueError:
            print("Precio inválido")