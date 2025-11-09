import requests
import json

def get_route(start_point, end_point, api_key):
    """
    Obtiene los datos de la ruta desde la API de Graphhopper.
    """
    url = f"https://graphhopper.com/api/1/route"
    
    query = {
        "key": api_key,
        "point": [start_point, end_point],
        "vehicle": "car",
        "locale": "es",  # Requisito: Traducir narrativa a español
        "instructions": True,
        "calc_points": True
    }
    
    try:
        response = requests.get(url, params=query)
        data = response.json()
        
        if response.status_code == 200:
            return data
        else:
            print(f"Error de la API: {data.get('message', 'Error desconocido')}")
            return None
            
    except requests.exceptions.ConnectionError as e:
        print(f"Error de Conexión: {e}")
        return None

def main():
    """
    Función principal para pedir ubicaciones e imprimir detalles de la ruta.
    """
    # Requisito: Traducir textos
    api_key = input("Ingresa tu API Key de Graphhopper: ")
    
    while True:
        # Requisito: Implementar opción para salir con 's' o 'salir'
        start_coords = input("Ingresa Coordenadas de Inicio (Lat,Lon) o 's' para salir: ")
        if start_coords.lower() in ['s', 'salir']:
            print("Saliendo del programa...")
            break
            
        end_coords = input("Ingresa Coordenadas de Destino (Lat,Lon) o 's' para salir: ")
        if end_coords.lower() in ['s', 'salir']:
            print("Saliendo del programa...")
            break

        route_data = get_route(start_coords, end_coords, api_key)
        
        if route_data and "paths" in route_data:
            path = route_data["paths"][0]
            
            # Extraer datos
            distance_meters = path["distance"]
            time_millis = path["time"]
            
            # Requisito: Traducir textos y formatear a dos decimales
            print("\n--- 🗺️ Resumen de la Ruta 🗺️ ---")
            print(f"Distancia: {distance_meters / 1000:.2f} km")
            print(f"Tiempo: {time_millis / 1000 / 60:.2f} minutos")
            
            # Requisito: Imprimir narrativa (ya viene en español por "locale=es")
            print("\n--- 🚗 Instrucciones (Narrativa) 🚗 ---")
            for instruction in path["instructions"]:
                dist_km = instruction['distance'] / 1000
                # Requisito: Formatear a dos decimales
                print(f"- {instruction['text']} (por {dist_km:.2f} km)")
            
            print("\n--------------------------\n")
            
        else:
            print("No se pudo encontrar una ruta. Revisa tus coordenadas y API key.")

if __name__ == "__main__":
    main()
    