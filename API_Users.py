import requests

base_url = "https://jsonplaceholder.typicode.com"

#endpoint get: consultar Usuarios
"""
response_get = requests.get(f"{base_url}/users")
print("GET USERS")
print("Codigo de Estado:", response_get.status_code)
print("Respuesta JSON: ", response_get.json())
"""
#endpoint post: crear Usuarios
"""
new_user = {
    "name": "Luis Miguel",
    "username": "Lewis",
    "email": "lewis@example.com",
}

response_post = requests.post(f"{base_url}/users", json=new_user)
print("POST USERS")
print("codigo de Estado:", response_post.status_code)
print("Respuesta JSON: ", response_post.json())
"""
#endpoint put: Actualizar Usuarios
"""
user_update = {
    "name": "Luis Oviedo",
    "username": "Lewis",
    "email": "lewis@example.com",
}

response_put = requests.put(f"{base_url}/users/1", json=user_update)
print("PUT USERS")
print("codigo de Estado:", response_put.status_code)
print("Respuesta JSON: ", response_put.json())
"""
#endpoint delete: Eliminar Usuarios

response_delete = requests.delete(f"{base_url}/users/1")

print("DELETE USERS")
print("codigo de Estado:", response_delete.status_code)
print("Respuesta JSON:", response_delete.json())


