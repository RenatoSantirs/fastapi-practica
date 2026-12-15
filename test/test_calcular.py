from probar import calcular_personas


def test_calcular_personas():
    reservas = [
        {"personas": 3, "estado": "confirmada"},
        {"personas": 5, "estado": "confirmada"},
        {"personas": 4, "estado": "cancelada"},
    ]

    resultado = calcular_personas(reservas)

    assert resultado == 8
