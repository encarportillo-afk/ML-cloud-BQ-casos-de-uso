# Cloud-Native ML Pipeline: Python & BigQuery Integration

Este proyecto demuestra la implementación de un pipeline de Machine Learning (MLOps) utilizando un enfoque **Data-to-Model**. En lugar de extraer grandes volúmenes de datos hacia un entorno local, se utiliza la capacidad de cómputo distribuido de **Google Cloud BigQuery ML** para entrenar y evaluar modelos mediante Python.

## Descripción del Proyecto
El objetivo es resolver tres casos de uso de negocio comunes mediante algoritmos de ML, integrando el flujo completo desde el preprocesamiento hasta la inferencia a través de una interfaz de software en Python.

### Casos de Uso:
1.  **Regresión Lineal:** Predicción de la duración de trayectos en sistemas de transporte público.
2.  **Clasificación Logística:** Identificación de propensión de compra en entornos de e-commerce.
3.  **Series Temporales (ARIMA+):** Pronóstico de demanda de tráfico basado en datos históricos.

## Stack Tecnológico
* **Lenguaje:** Python 3.9+
* **Cloud:** Google Cloud Platform (BigQuery ML)
* **Librerías:** `google-cloud-bigquery`, `pandas`, `pyarrow`
* **Seguridad:** IAM Roles & Service Accounts

## Arquitectura y Decisiones Técnicas
* **Eficiencia de Datos:** Se optó por BigQuery ML para reducir la latencia de transferencia de datos y aprovechar la escalabilidad de Google Cloud.
* **Modularidad:** El código está estructurado mediante una clase gestora (`BigQueryMLManager`) que separa la lógica de conexión de la ejecución de algoritmos.
* **Evaluación Programática:** Se integró **Pandas** para procesar las métricas de evaluación del modelo directamente desde los resultados de GCP, permitiendo una visualización clara del rendimiento (MAE, R2, F1-Score).

## Seguridad (Best Practices)
Este proyecto sigue el principio de **Mínimo Privilegio**:
* Uso de **Service Accounts** con roles restringidos (`BigQuery Data Editor` y `Job User`).
* Gestión de credenciales mediante variables de entorno para evitar la exposición de llaves JSON.
* Archivo `.gitignore` configurado para proteger información sensible.

## Instalación y Uso

1. **Clonar el repositorio:**
   git clone https://github.com/encarportillo-afk/ML-cloud-BQ-casos-de-uso.git