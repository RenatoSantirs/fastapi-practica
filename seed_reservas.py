
from datetime import datetime, timedelta

from app.database import SessionLocal
from app.models_reservas import Restaurante, Comensal, Reserva

db = SessionLocal()

try:
    # Crear restaurantes
    restaurantes = [
        Restaurante(
            nombre="La Terraza",
            direccion="Av. Lima 200"
        ),
        Restaurante(
            nombre="Sabor Peruano",
            direccion="Av. Arequipa 300"
        ),
        Restaurante(
            nombre="El Buen Sabor",
            direccion="Av. Brasil 400"
        )
    ]

    # Crear comensales
    comensales = [
        Comensal(
            nombre="Maria",
            email="maria@example.com"
        ),
        Comensal(
            nombre="Carlos",
            email="carlos@example.com"
        ),
        Comensal(
            nombre="Pedro",
            email="pedro@example.com"
        )
    ]

    db.add_all(restaurantes + comensales)
    db.flush()

    # Crear reservas usando los objetos creados
    reservas = [
        Reserva(
            fecha=datetime.now() + timedelta(days=1),
            numero_personas=2,
            restaurante=restaurantes[0],
            comensal=comensales[0]
        ),
        Reserva(
            fecha=datetime.now() + timedelta(days=2),
            numero_personas=4,
            restaurante=restaurantes[1],
            comensal=comensales[1]
        ),
        Reserva(
            fecha=datetime.now() + timedelta(days=3),
            numero_personas=3,
            restaurante=restaurantes[2],
            comensal=comensales[0]
        ),
        Reserva(
            fecha=datetime.now() + timedelta(days=4),
            numero_personas=5,
            restaurante=restaurantes[0],
            comensal=comensales[2]
        )
    ]

    db.add_all(reservas)
    db.commit()

    print("Datos creados correctamente")

except Exception:
    db.rollback()
    raise

finally:
    db.close()
