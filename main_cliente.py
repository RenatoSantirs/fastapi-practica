from cliente_reservas import listar_reservas

reservas = listar_reservas()

if reservas is not None:
    for reserva in reservas:
        print(reserva)
