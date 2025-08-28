import requests


# API Key de OpenWeatherMap (Reemplaza con tu propia clave)

API_KEY = "23754fc7c3dce703a45d3856987803d1"

# Ciudad para consultar el clima

ciudad = "Molagavita"

#URL de la API con la API key

url = f"http://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={API_KEY}&units=metric&lang=es"

# Realizar lz peticion GET a la API

response = requests.get(url)

# Verificar si la respuesta fue exitosa

if response.status_code == 200:
    datos = response.json() # Convertir a JSON
    
    #Extraer datos relevantes
    
    temperatura = datos["main"]["temp"]
    humedad = datos["main"]["humidity"]
    descripcion = datos["weather"][0]["description"]
    
    # Imprimir la informacion del clima
    
    print(f"🌎 Clima en {ciudad}")
    print(f"🌡 Temperatura: {temperatura} °C")
    print(f"💧 Humedad: {humedad}%")
    print(f"☀ Descripcion: {descripcion.capitalize()}")
else:
    print("❌ Error al obtener datos. Verifica la API key y la ciudad")