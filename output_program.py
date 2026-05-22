import time

sala = False      # luz: apagada por defecto
sala_brillo = 100  # brillo inicial al 100%
cocina = False      # luz: apagada por defecto
temperatura = 10         # sensor: valor inicial
movimiento = 1         # sensor: valor inicial

if (temperatura < 15) and (movimiento == 1):
    print("[regla activa] condicion: (temperatura < 15) and (movimiento == 1)")
    sala = True
    print("[encender] sala -> ON")
    cocina = True
    print("[encender] cocina -> ON")
    print("[esperar] 10s...")
    time.sleep(10)
    cocina = False
    print("[apagar] cocina -> OFF")
    sala_brillo = 50
    print("[ajustar] sala -> 50%")
