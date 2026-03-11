class EntrenadorRegresionLineal:
    nombre_modelo = "taxifare_model"
    nombre_columna_prediccion = "predicted_total_fare"
    mensaje_prediccion = "TARIFA_TOTAL_ESTIMADA"

    @staticmethod
    def consulta_entrenamiento(id_dataset: str) -> str:
        return f"""
        CREATE OR REPLACE MODEL `{id_dataset}.taxifare_model`
        OPTIONS(model_type='linear_reg', input_label_cols=['total_fare']) AS
        WITH parametros AS (
            SELECT 1 AS entrenamiento, 2 AS evaluacion
        ),
        nombres_dia AS (
            SELECT ['Sun', 'Mon', 'Tues', 'Wed', 'Thurs', 'Fri', 'Sat'] AS dias_semana
        ),
        viajes_taxi AS (
            SELECT
                tolls_amount + fare_amount AS total_fare,
                dias_semana[ORDINAL(EXTRACT(DAYOFWEEK FROM pickup_datetime))] AS dayofweek,
                EXTRACT(HOUR FROM pickup_datetime) AS hourofday,
                SQRT(POW(pickup_longitude - dropoff_longitude, 2) + POW(pickup_latitude - dropoff_latitude, 2)) AS dist,
                SQRT(POW(pickup_longitude - dropoff_longitude, 2)) AS longitude,
                SQRT(POW(pickup_latitude - dropoff_latitude, 2)) AS latitude,
                passenger_count AS passengers
            FROM `nyc-tlc.yellow.trips`, nombres_dia, parametros
            WHERE trip_distance > 0
                AND fare_amount BETWEEN 6 AND 200
                AND pickup_longitude > -75
                AND pickup_longitude < -73
                AND dropoff_longitude > -75
                AND dropoff_longitude < -73
                AND pickup_latitude > 40
                AND pickup_latitude < 42
                AND dropoff_latitude > 40
                AND dropoff_latitude < 42
                AND MOD(ABS(FARM_FINGERPRINT(CAST(pickup_datetime AS STRING))), 1000) = parametros.entrenamiento
        )
        SELECT *
        FROM viajes_taxi
        """

    @staticmethod
    def consulta_evaluacion(id_dataset: str) -> str:
        return f"""
        SELECT
            SQRT(mean_squared_error) AS rmse
        FROM ML.EVALUATE(
            MODEL `{id_dataset}.taxifare_model`,
            (
                WITH parametros AS (
                    SELECT 1 AS entrenamiento, 2 AS evaluacion
                ),
                nombres_dia AS (
                    SELECT ['Sun', 'Mon', 'Tues', 'Wed', 'Thurs', 'Fri', 'Sat'] AS dias_semana
                ),
                viajes_taxi AS (
                    SELECT
                        tolls_amount + fare_amount AS total_fare,
                        dias_semana[ORDINAL(EXTRACT(DAYOFWEEK FROM pickup_datetime))] AS dayofweek,
                        EXTRACT(HOUR FROM pickup_datetime) AS hourofday,
                        SQRT(POW(pickup_longitude - dropoff_longitude, 2) + POW(pickup_latitude - dropoff_latitude, 2)) AS dist,
                        SQRT(POW(pickup_longitude - dropoff_longitude, 2)) AS longitude,
                        SQRT(POW(pickup_latitude - dropoff_latitude, 2)) AS latitude,
                        passenger_count AS passengers
                    FROM `nyc-tlc.yellow.trips`, nombres_dia, parametros
                    WHERE trip_distance > 0
                        AND fare_amount BETWEEN 6 AND 200
                        AND pickup_longitude > -75
                        AND pickup_longitude < -73
                        AND dropoff_longitude > -75
                        AND dropoff_longitude < -73
                        AND pickup_latitude > 40
                        AND pickup_latitude < 42
                        AND dropoff_latitude > 40
                        AND dropoff_latitude < 42
                        AND MOD(ABS(FARM_FINGERPRINT(CAST(pickup_datetime AS STRING))), 1000) = parametros.evaluacion
                )
                SELECT *
                FROM viajes_taxi
            )
        )
        """

    @staticmethod
    def consulta_prediccion_muestra() -> str:
        return """
        SELECT
            'Thurs' AS dayofweek,
            17 AS hourofday,
            0.024 AS dist,
            0.018 AS longitude,
            0.016 AS latitude,
            2 AS passengers
        """
