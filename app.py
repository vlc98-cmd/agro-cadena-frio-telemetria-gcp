from google.cloud import bigquery
from flask import Flask, render_template_string

app = Flask(__name__)
client = bigquery.Client()

QUERY = """
SELECT
  vehiculo_id,
  ruta,
  producto,
  COUNT(*) AS total_lecturas,
  ROUND(AVG(temp_c), 2) AS temp_promedio_c,
  ROUND(MAX(temp_c), 2) AS temp_maxima_c,
  ROUND(AVG(amperaje_compresor), 2) AS amperaje_prom_a,
  CASE
    WHEN MAX(temp_c) > 5.0 THEN 'ALERTA CRÍTICA: Revisar compresor / sello'
    WHEN AVG(temp_c) > 4.2 THEN 'PRECAUCIÓN: Desviación térmica leve'
    ELSE 'ÓPTIMO: Cadena de frío estable'
  END AS estado_operativo
FROM `portafolio-datos-gcp-telem.agro_telemetria.lecturas_sensores`
GROUP BY vehiculo_id, ruta, producto
ORDER BY temp_maxima_c DESC
"""

@app.route("/")
def index():
    df = client.query(QUERY).to_dataframe()
    tabla_html = df.to_html(index=False, classes="table")
    return render_template_string("""
    <style>
      body { font-family: Arial, sans-serif; margin: 40px; background: #f4f6f9; }
      h2 { color: #0b5394; }
      table { border-collapse: collapse; width: 100%; max-width: 980px; background: white; box-shadow: 0 2px 8px rgba(0,0,0,0.08); }
      th, td { border: 1px solid #dee2e6; padding: 11px 14px; text-align: left; font-size: 14px; }
      th { background-color: #0b5394; color: white; }
      tr:nth-child(even) { background-color: #f8f9fa; }
    </style>
    <h2>Monitor de Cadena de Frío y Telemetría de Flota (BigQuery + Docker)</h2>
    <p>Análisis SQL de temperatura y amperaje de compresores en rutas de acopio lácteo</p>
    {{ tabla | safe }}
    """, tabla=tabla_html)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
