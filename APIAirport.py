import requests 

API_key = "izwBNjNqtHimhTzF7sRsSbZX"

origen =input("🚁 Ingrese el aereopuerto de origen: ")
destino = input("🚁 Ingrese el aereopuerto de destino: ")

url = "https://airportgap.com/api/airports/distance"

params = {
    "from": origen, 
    "to": destino,
    "key": API_key
    }

response = requests.post(url, params=params)

if response.status_code == 200:
    datos = response.json()
    
    origen = datos["data"]["attributes"]["from_airport"]
    destino = datos["data"]["attributes"]["to_airport"]
    distancia = datos["data"]["attributes"]["kilometers"]
    
    
    
    print(f"✈️  Distancia de los Aereopurtos:")
    print(f"🌍 Aereopuerto origen: {origen['name']}")
    print(f"Iata: {origen['iata']}")
    print(f"ciudad: {origen['city']}")
    print(f"pais: {origen['country']}")
    
    print(f"🌍 Aereopuerto destino: {destino['name']}")
    print(f"Iata: {destino['iata']}")
    print(f"ciudad: {destino['city']}")
    print(f"pais: {destino['country']}")
    
    print(f"🚁 Distancia: {distancia} km")
else:
    print("❌ Error al obtener los datos.")