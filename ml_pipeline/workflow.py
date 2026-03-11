from ml_pipeline.config import Configuracion
from ml_pipeline.core import GestorMLBigQuery
from ml_pipeline.models import EntrenadorArimaPlus, EntrenadorRegresionLineal, EntrenadorRegresionLogistica


def entrenar_modelo(gestor: GestorMLBigQuery, nombre_visible: str, nombre_modelo: str, consulta: str) -> None:
    print(f"Iniciando entrenamiento del modelo {nombre_visible}: {nombre_modelo}")
    gestor.ejecutar_consulta(consulta)
    print(f"Modelo entrenado correctamente: {nombre_visible}: {nombre_modelo}")


def evaluar_modelo(nombre_visible: str, metricas) -> None:
    print(f"Resultados de ML.EVALUATE para {nombre_visible}")
    print(metricas.to_string(index=False))


def ejecutar_flujo(configuracion: Configuracion) -> None:
    gestor = GestorMLBigQuery(configuracion.id_proyecto, configuracion.id_dataset)

    regresion_lineal = EntrenadorRegresionLineal()
    regresion_logistica = EntrenadorRegresionLogistica()
    arima_plus = EntrenadorArimaPlus()

    entrenar_modelo(
        gestor,
        "regresion lineal",
        regresion_lineal.nombre_modelo,
        regresion_lineal.consulta_entrenamiento(gestor.id_dataset),
    )
    entrenar_modelo(
        gestor,
        "regresion logistica",
        regresion_logistica.nombre_modelo,
        regresion_logistica.consulta_entrenamiento(gestor.id_dataset),
    )
    entrenar_modelo(
        gestor,
        "ARIMA_PLUS",
        arima_plus.nombre_modelo,
        arima_plus.consulta_entrenamiento(gestor.id_dataset),
    )

    metricas_lineales = gestor.ejecutar_consulta_dataframe(regresion_lineal.consulta_evaluacion(gestor.id_dataset))
    metricas_logisticas = gestor.evaluar_modelo(regresion_logistica.nombre_modelo)
    metricas_arima = gestor.evaluar_modelo(arima_plus.nombre_modelo)

    evaluar_modelo("regresion lineal", metricas_lineales)
    evaluar_modelo("regresion logistica", metricas_logisticas)
    evaluar_modelo("ARIMA_PLUS", metricas_arima)

    prediccion = gestor.predecir(regresion_lineal.nombre_modelo, regresion_lineal.consulta_prediccion_muestra())
    if regresion_lineal.nombre_columna_prediccion in prediccion.columns:
        valor_predicho = prediccion[regresion_lineal.nombre_columna_prediccion][0]
        print(f"{regresion_lineal.mensaje_prediccion}: {valor_predicho:.2f}")
    else:
        print(prediccion)
