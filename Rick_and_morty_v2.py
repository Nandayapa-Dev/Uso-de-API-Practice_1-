

import requests

BASE_URL = "https://rickandmortyapi.com/api/character"

def obtener_personajes(page=1, filtros=None):
    params = {"page": page}
    if filtros:
        params.update(filtros)
    response = requests.get(BASE_URL, params=params)
    response.raise_for_status()
    return response.json()

def obtener_todos_personajes(filtros=None):
    personajes = []
    data = obtener_personajes(1, filtros)
    personajes.extend(data.get("results", []))
    info = data.get("info", {})

    while info.get("next"):
        response = requests.get(info["next"])
        response.raise_for_status()
        d = response.json()
        personajes.extend(d.get("results", []))
        info = d.get("info", {})

    return personajes

def obtener_por_id(ids):
    if isinstance(ids, list):
        path = BASE_URL + "/" + ",".join(str(i) for i in ids)
    else:
        path = BASE_URL + f"/{ids}"
    resp = requests.get(path)
    resp.raise_for_status()
    return resp.json()

def menu():
    while True:
        print("\n=== Menú Rick & Morty API ===")
        print("1. Ver personajes (paginados)")
        print("2. Buscar personaje por ID")
        print("3. Buscar varios personajes por IDs")
        print("4. Buscar personajes por nombre")
        print("5. Buscar personajes por nombre y estado")
        print("6. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            page = input("Número de página (ej. 1): ")
            data = obtener_personajes(page=int(page))
            for p in data["results"]:
                print(f"- {p['id']}: {p['name']} ({p['status']} - {p['species']})")

        elif opcion == "2":
            pid = input("ID del personaje: ")
            personaje = obtener_por_id(int(pid))
            print(f"{personaje['id']}: {personaje['name']} - {personaje['status']} ({personaje['species']})")

        elif opcion == "3":
            ids = input("IDs separados por coma (ej. 1,2,3): ")
            ids = [int(i.strip()) for i in ids.split(",")]
            personajes = obtener_por_id(ids)
            for p in personajes:
                print(f"- {p['id']}: {p['name']} ({p['status']})")

        elif opcion == "4":
            nombre = input("Nombre a buscar (ej. Rick): ")
            resultados = obtener_todos_personajes({"name": nombre})
            print(f"Se encontraron {len(resultados)} personajes con nombre '{nombre}':")
            for p in resultados:
                print(f"- {p['id']}: {p['name']} ({p['status']} - {p['species']})")

        elif opcion == "5":
            nombre = input("Nombre (ej. Rick): ")
            estado = input("Estado (alive, dead, unknown): ")
            resultados = obtener_todos_personajes({"name": nombre, "status": estado})
            print(f"Se encontraron {len(resultados)} resultados:")
            for p in resultados:
                print(f"- {p['id']}: {p['name']} ({p['status']})")

        elif opcion == "6":
            print("¡Hasta luego! 👋")
            break
        else:
            print("Opción no válida, intenta de nuevo.")

if __name__ == "__main__":
    menu()