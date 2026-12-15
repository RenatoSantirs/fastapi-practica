import asyncio
import httpx

URL = "http://127.0.0.1:8000"


async def listar_reservas():
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{URL}/reservas/n1", timeout=10)

        response.raise_for_status()

        return response.json()


async def obtener_reserva(id_reserva):
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{URL}/reservas/n1/{id_reserva}")
        response.raise_for_status()
        return response.json()


async def main():

    resultados = await asyncio.gather(listar_reservas(), obtener_reserva(1))

    reservas = resultados[0]
    reserva = resultados[1]

    print("Todas las reservas:")
    for item in reservas:
        print(item)

    print("\nReserva individual:")
    print(reserva)


if __name__ == "__main__":
    asyncio.run(main())
