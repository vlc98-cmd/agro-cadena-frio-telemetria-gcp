# Monitor de Cadena de Frío y Telemetría de Flota (GCP + BigQuery + Docker)

Pipeline de ingeniería de datos e IoT diseñado para monitorear temperatura y consumo eléctrico (amperaje de compresores) en rutas de acopio y distribución de productos lácteos, cruzando diagnóstico electromecánico con analítica SQL en la nube.

## Problema Resuelto
Detectar en tiempo real desviaciones térmicas (`> 4.2 °C`) y sobrecargas en equipos de refrigeración vehicular antes de que comprometan la calidad del producto o generen fallas mecánicas en ruta.

## Arquitectura y Stack
* **Ingesta y Almacenamiento:** Generación de telemetría CSV y carga mediante BigQuery CLI (`bq load`) en **Google Cloud BigQuery**.
* **Procesamiento SQL:** Agregaciones (`AVG`, `MAX`, `COUNT`) y clasificación operativa mediante lógica `CASE WHEN`.
* **Aplicación y Contenedores:** Python 3.11, Flask, Pandas y Docker.

## Demostración en Vivo

![Monitor de Cadena de Frío en vivo](demo-cadena-frio.png)
