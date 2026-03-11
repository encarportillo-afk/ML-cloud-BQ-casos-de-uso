import os
from dotenv import load_dotenv

from ml_pipeline.config import Configuracion
from ml_pipeline.workflow import ejecutar_flujo


def obtener_variable_entorno(nombre: str) -> str:
    valor = os.getenv(nombre)
    if not valor:
        raise ValueError(f"Falta la variable de entorno obligatoria: {nombre}")
    return valor


if __name__ == "__main__":
    load_dotenv()
    ruta_credenciales = obtener_variable_entorno("GOOGLE_APPLICATION_CREDENTIALS")
    if not os.path.exists(ruta_credenciales):
        raise FileNotFoundError(f"No se encontro el archivo de credenciales: {ruta_credenciales}")

    id_proyecto = obtener_variable_entorno("BQ_PROJECT_ID")
    id_dataset = obtener_variable_entorno("BQ_DATASET_ID")

    configuracion = Configuracion(id_proyecto=id_proyecto, id_dataset=id_dataset)
    ejecutar_flujo(configuracion)