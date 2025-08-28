import requests

Base_url = "https://api.escuelajs.co/api/v1/"

while True:
    def menu_opciones():
    
        print("===================================================")
        print("\n 📚 Bienvenido a la API de Platzi Store - CRUD 📚")
        print("===================================================")
        print("1. Consultar Productos ")
        print("2. Consultar Productos Especificos")
        print("3. Crear nuevo Producto")
        print("4. Actualizar Producto")
        print("5. Eliminar Producto")
        print("6. Salir del Menu")
        print("===================================================")
    
        option = input("Seleccione una opcion(1-6): ")
        
    
        if option =="1":
            cantidad_productos = int(input("Ingrese la cantidad de prodcutos a consultar: "))
            response_get = requests.get(f"{Base_url}products?limit={cantidad_productos}")
            datos = response_get.json()
            
            limite = datos[:cantidad_productos]
            
            print("GET PRODUCTS")
            print("Codigo de Estado:", response_get.status_code)
            print(f"Mostrando {len(limite)} productos de {len(datos)} disponibles: ")
            
            for i, producto in enumerate(limite):
                print(f"\n-------------------- Producto {i+1} ------------------")
                print("\nID del Producto : ", producto["id"])
                print("Titulo:", producto["title"])
                print("Precio: ", producto["price"])
                print("Descripcion: ", producto["description"][:20])
                print("ID de la Categoria: ", producto["category"]["id"])
                print("Imagen: ", producto["category"]["image"])
            
        elif option =="2":
            id = input("Ingrese el Id del producto: ")
            response_get = requests.get(f"{Base_url}products/{id}")
            datos = response_get.json()
            print(f"\n-------------------- Producto  ------------------")
            print("\nID del Producto : ", datos["id"])
            print("Titulo:", datos["title"])
            print("Precio: ", datos["price"])
            print("Descripcion: ", datos["description"][:20])
            print("ID de la Categoria: ", datos["category"]["id"])
            print("Imagen: ", datos["category"]["image"])
        
        elif option =="3":
            
            titulo = input("Ingrese el titulo del producto: ")
            Precio = int(input("Ingrese el precio del producto: "))
            despcripcion = input("Ingrese una descripcion del producto: ")
            categoria = int(input("Ingrese la categoria del producto: "))
            imagen = input("Ingrese la imagen del producto: ")
            
            new_product = {
                "title": titulo,
                "price": Precio,
                "description": despcripcion,
                "categoryId": categoria,
                "images": [
                    imagen
                    ]
                }
            response_post = requests.post(f"{Base_url}products/", json=new_product)
            datos_post = response_post.json()
            print("POST Crear Producto")
            print(f"\n-------------------- Producto  ------------------")
            print("\nID del Producto : ", datos_post["id"])
            print("Titulo:", datos_post["title"])
            print("Precio: ", datos_post["price"])
            print("Descripcion: ", datos_post["description"][:20])
            print("ID de la Categoria: ", datos_post["category"]["id"])
            print("Imagen: ", datos_post["category"]["image"])
        
        elif option =="4":
            
            id_producto = input("Ingrese el ID del producto a Actualizar: ")
            
            titulo_nuevo = input("Ingrese el nuevo titulo del producto: ")
            Precio_nuevo = int(input("Ingrese el nuevo precio del producto: "))
            nueva_despcripcion = input("Ingrese una nueva descripcion del producto: ")
            nueva_imagen = input("Ingrese la nueva imagen del producto: ")
            
            product_updated = {
                "title": titulo_nuevo,
                "price": Precio_nuevo,
                "description": nueva_despcripcion,
                "images": [
                    nueva_imagen
                    ]
                }
            response_put = requests.put(f"{Base_url}products/{id_producto}", json=product_updated)
            datos_put = response_put.json()
            
            if "id" not in datos_put:
                datos_put["id"] = int(id_producto)
                if "title" not in datos_put:
                    datos_put["title"] = titulo_nuevo
                    if "price" not in datos_put:
                        datos_put["price"] = Precio_nuevo
                        if "description" not in datos_put:
                            datos_put["description"] = nueva_despcripcion
                            if "category" not in datos_put:
                                datos_put["category"] = { "image": nueva_imagen}
            
            print("Codigo de Estado:", response_put.status_code)
            print(f"\n-------------------- Producto {id_producto} ------------------")
            print("\nID del Producto : ", datos_put["id"])
            print("Titulo:", datos_put["title"])
            print("Precio: ", datos_put["price"])
            print("Descripcion: ", datos_put["description"][:20])
            
            print("Imagen: ", datos_put["category"]["image"])
    
        elif option =="5":
            comando = input("Ingrese el id del producto a eliminar: ")
            response_delete = requests.delete(f"{Base_url}products/{comando}")
            print(f"\nDELETE /products/{comando}")
            print("Código de Estado:", response_delete.status_code)
            print("Respuesta JSON:", response_delete.json())
            print("✅ Producto eliminado exitosamente")
        
        elif option =="6":
            print("Saliendo del Menu...")
            exit()
        else:
            print("Opcion no valida, Por favor verifique")
    
    menu_opciones()
    break
