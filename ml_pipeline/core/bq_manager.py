from google.api_core import exceptions
from google.cloud import bigquery


class GestorMLBigQuery:
    def __init__(self, id_proyecto: str, id_dataset: str) -> None:
        self.cliente = bigquery.Client(project=id_proyecto)
        self.id_dataset = f"{id_proyecto}.{id_dataset}"

    def ejecutar_consulta(self, consulta: str):
        trabajo = self.cliente.query(consulta)
        trabajo.result()
        return trabajo

    def ejecutar_consulta_dataframe(self, consulta: str):
        trabajo = self.cliente.query(consulta)
        return self._convertir_a_dataframe(trabajo)

    def evaluar_modelo(self, nombre_modelo: str):
        consulta = f"SELECT * FROM ML.EVALUATE(MODEL `{self.id_dataset}.{nombre_modelo}`)"
        trabajo = self.cliente.query(consulta)
        return self._convertir_a_dataframe(trabajo)

    def predecir(self, nombre_modelo: str, consulta_muestra: str):
        consulta = f"SELECT * FROM ML.PREDICT(MODEL `{self.id_dataset}.{nombre_modelo}`, ({consulta_muestra}))"
        trabajo = self.cliente.query(consulta)
        return self._convertir_a_dataframe(trabajo)

    @staticmethod
    def _convertir_a_dataframe(trabajo):
        try:
            return trabajo.to_dataframe()
        except exceptions.PermissionDenied as error:
            if "bigquery.readsessions.create" not in str(error):
                raise
            return trabajo.to_dataframe(create_bqstorage_client=False)
