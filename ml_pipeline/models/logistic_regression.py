class EntrenadorRegresionLogistica:
    nombre_modelo = "ga_purchase_model"

    @staticmethod
    def consulta_entrenamiento(id_dataset: str) -> str:
        return f"""
        CREATE OR REPLACE MODEL `{id_dataset}.ga_purchase_model`
        OPTIONS(model_type='logistic_reg', labels=['label']) AS
        SELECT
            IF(totals.transactions IS NOT NULL, 1, 0) AS label,
            device.operatingSystem AS os,
            device.isMobile AS is_mobile
        FROM `bigquery-public-data.google_analytics_sample.ga_sessions_*`
        WHERE _TABLE_SUFFIX BETWEEN '20170801' AND '20170815'
        """
