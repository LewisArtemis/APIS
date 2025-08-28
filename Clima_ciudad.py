import requests

def conocer_clima():
    API_KEY = input("🔐 Ingrese la API key del clima:")
    ciudad = input("🌎 Ingrese la ciudad para consultar el clima: ")
    url = f"http://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={API_KEY}&units=metric&lang=es"
    
    response = requests.get(url)
    if response.status_code == 200:
        datos = response.json() 
        identificador = datos["id"]
        temperatura = datos["main"]["temp"]
        humedad = datos["main"]["humidity"]
        descripcion = datos["weather"][0]["description"]
        visibilidad = datos["visibility"]
        
        print(f"🌎 Clima en {ciudad}")
        print(f"🔎 ID: {identificador}")
        print(f"🌡 Temperatura: {temperatura} °C")
        print(f"💧 Humedad: {humedad}%")
        print(f"☀ Descripcion: {descripcion.capitalize()}")
        print(f"🌞 Visibilidad: {visibilidad} km")
    else:
        print("❌ Error al obtener datos. Verifica la API key y la ciudad")

conocer_clima()