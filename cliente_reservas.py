import httpx

URL = "http://127.0.0.1:8000"


def listar_reservas():
    try:
        response = httpx.get(f"{URL}/reservas/n1", timeout=10)
        response.raise_for_status()
        return response.json()

    except httpx.HTTPStatusError as error:
        print("Error HTTP:", error.response.status_code)

    except httpx.RequestError as error:
        print("Error de conexión:", error)

    return None


def crear_reserva(datos):
    try:
        response = httpx.post(f"{URL}/reservas/", json=datos, timeout=10)
        response.raise_for_status()
        return response.json()

    except httpx.HTTPStatusError as error:
        print("Error HTTP:", error.response.status_code)

    except httpx.RequestError as error:
        print("Error de conexión:", error)

    return None


def actualizar_reserva(id_reserva, datos):
    try:
        response = httpx.patch(f"{URL}/reservas/{id_reserva}", json=datos, timeout=10)
        response.raise_for_status()
        return response.json()

    except httpx.HTTPStatusError as error:
        print("Error HTTP:", error.response.status_code)

    except httpx.RequestError as error:
        print("Error de conexión:", error)

    return None


def eliminar_reserva(id_reserva):
    try:
        response = httpx.delete(f"{URL}/reservas/{id_reserva}", timeout=10)
        response.raise_for_status()
        return response.status_code

    except httpx.HTTPStatusError as error:
        print("Error HTTP:", error.response.status_code)

    except httpx.RequestError as error:
        print("Error de conexión:", error)

    return None
