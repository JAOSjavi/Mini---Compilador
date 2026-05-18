import time

sala = False      # luz: apagada por defecto
sala_brillo = 100  # brillo inicial al 100%
cocina = False      # luz: apagada por defecto
temperatura = 10         # sensor: valor inicial
movimiento = 1         # sensor: valor inicial

if (temperatura < 15) and (movimiento == 1):
    sala = True
    cocina = True
    time.sleep(10)
    cocina = False
    sala_brillo = 50
