import csv
import random
from datetime import datetime, timedelta

rutas = [
    ("TRK-101", "San Pedro de los Milagros - Planta Medellín", "Leche Cruda", 2.8),
    ("TRK-104", "Entrerríos - Planta Medellín", "Quesito y Cuajada", 3.1),
    ("TRK-208", "Santa Rosa de Osos - Planta Medellín", "Leche Cruda", 6.4),
    ("TRK-312", "La Unión - Planta Oriente", "Crema de Leche", 2.9),
    ("TRK-405", "Donmatías - Planta Medellín", "Derivados Lácteos", 5.2),
    ("TRK-519", "Rionegro - Centro Distribución", "Yogur y Kumis", 3.4),
]

base_time = datetime(2026, 12, 11, 5, 0, 0)

with open("telemetria_flota.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["timestamp", "vehiculo_id", "ruta", "producto", "temp_c", "amperaje_compresor", "puerta_abierta"])
    for i in range(300):
        vehiculo, ruta, prod, temp_base = random.choice(rutas)
        ts = (base_time + timedelta(minutes=i * 2)).strftime("%Y-%m-%d %H:%M:%S")
        temp = round(temp_base + random.uniform(-0.6, 0.9), 2)
        amperaje = round(14.5 + (temp - 3.0) * 1.8 + random.uniform(-0.5, 0.5), 2)
        puerta = 1 if (temp > 5.5 and random.random() > 0.6) else 0
        writer.writerow([ts, vehiculo, ruta, prod, temp, amperaje, puerta])

print("Archivo telemetria_flota.csv generado con 300 lecturas.")
