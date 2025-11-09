import requests
import json

# 1. Definir la URL de la API (la que sí funciona)
url = "https://jsonplaceholder.typicode.com/posts/1"

# 2. Realizar la solicitud GET
print(f"Haciendo solicitud a: {url}")
response = requests.get(url)

# 3. Imprimir el código de estado (debería ser 200)
print(f"Status Code: {response.status_code}")

# 4. Imprimir los datos JSON de la respuesta
print("\n--- Datos de la API ---")
# usamos json.dumps para que se vea bonito (indent=4)
print(json.dumps(response.json(), indent=4))
