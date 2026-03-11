class EntrenadorArimaPlus:
    nombre_modelo = "web_traffic_forecast_model"

    @staticmethod
    def consulta_entrenamiento(id_dataset: str) -> str:
        return f"""
        CREATE OR REPLACE MODEL `{id_dataset}.web_traffic_forecast_model`
        OPTIONS(
            model_type='ARIMA_PLUS',
            time_series_timestamp_col='date',
            time_series_data_col='visits',
            data_frequency='DAILY'
        ) AS
        SELECT
            PARSE_DATE('%Y%m%d', date) AS date,
            SUM(totals.visits) AS visits
        FROM `bigquery-public-data.google_analytics_sample.ga_sessions_*`
        WHERE _TABLE_SUFFIX BETWEEN '20170701' AND '20170831'
        GROUP BY date
        ORDER BY date
        """
