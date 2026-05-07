import json
import os
from ecommerce.processor import get_metrics

def run_demo():
    # Ruta al archivo de datos
    data_path = os.path.join("data", "events.json")
    
    # Cargar eventos desde el archivo JSON
    try:
        with open(data_path, "r", encoding="utf-8") as f:
            sample_events = json.load(f)
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {data_path}")
        return
    except json.JSONDecodeError:
        print(f"Error: El archivo {data_path} no tiene un formato JSON válido")
        return

    
    result = get_metrics(
        sample_events,
        country="CR",
        from_date="2026-05-03T00:00:00Z",
        to_date="2026-05-04T23:59:59Z",
    )
    
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    run_demo()
