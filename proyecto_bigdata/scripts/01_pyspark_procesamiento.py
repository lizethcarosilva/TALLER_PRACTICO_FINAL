"""
Parte 1 - Procesamiento con PySpark
Carga, limpieza y análisis inicial del dataset de ventas.
"""
from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.types import (
    DateType,
    DoubleType,
    IntegerType,
    StringType,
    StructField,
    StructType,
    TimestampType,
)

BASE = Path(__file__).resolve().parents[1]
DATA_PATH = str(BASE / "data" / "ventas_500k.csv")
OUTPUT_PARQUET = str(BASE / "output" / "ventas_limpio.parquet")
OUTPUT_CSV = str(BASE / "output" / "ventas_limpio.csv")


def crear_spark():
    return (
        SparkSession.builder.appName("TallerBigData_Ventas")
        .master("local[*]")
        .config("spark.sql.adaptive.enabled", "true")
        .config("spark.driver.memory", "4g")
        .getOrCreate()
    )


def cargar_datos(spark):
    print("=" * 60)
    print("1. CARGA DEL DATASET CON PYSPARK")
    print("=" * 60)

    df_inferido = (
        spark.read.option("header", True)
        .option("inferSchema", True)
        .csv(DATA_PATH)
    )
    print("\nEsquema inferido:")
    df_inferido.printSchema()

    schema = StructType(
        [
            StructField("Order_ID", IntegerType(), False),
            StructField("Product", StringType(), True),
            StructField("Category", StringType(), True),
            StructField("Region", StringType(), True),
            StructField("Sales", DoubleType(), True),
            StructField("Profit", DoubleType(), True),
            StructField("Quantity", IntegerType(), True),
            StructField("Customer_Segment", StringType(), True),
            StructField("Shipping_Cost", DoubleType(), True),
            StructField("Order_Date", TimestampType(), True),
        ]
    )

    df = (
        spark.read.option("header", True)
        .schema(schema)
        .csv(DATA_PATH)
    )
    return df


def limpiar_datos(df):
    print("\n" + "=" * 60)
    print("2. LIMPIEZA DE DATOS")
    print("=" * 60)

    nulos_antes = df.filter(
        F.col("Sales").isNull()
        | F.col("Profit").isNull()
        | F.col("Product").isNull()
    ).count()
    print(f"Registros con nulos críticos (antes): {nulos_antes}")

    df = df.dropna(subset=["Sales", "Profit", "Product", "Category", "Region"])

    df = df.withColumn("Sales", F.col("Sales").cast(DoubleType()))
    df = df.withColumn("Profit", F.col("Profit").cast(DoubleType()))
    df = df.withColumn("Quantity", F.col("Quantity").cast(IntegerType()))
    df = df.withColumn("Shipping_Cost", F.col("Shipping_Cost").cast(DoubleType()))
    df = df.withColumn("Order_Date", F.col("Order_Date").cast(TimestampType()))
    df = df.withColumn("Order_Date", F.col("Order_Date").cast(DateType()))

    duplicados = df.count() - df.dropDuplicates(["Order_ID"]).count()
    print(f"Duplicados por Order_ID: {duplicados}")
    df = df.dropDuplicates(["Order_ID"])

    df = df.filter((F.col("Sales") >= 0) & (F.col("Quantity") > 0))

    print(f"Registros después de limpieza: {df.count():,}")
    return df


def analisis_inicial(df):
    print("\n" + "=" * 60)
    print("3. ANÁLISIS INICIAL")
    print("=" * 60)

    total_registros = df.count()
    total_columnas = len(df.columns)
    print(f"Cantidad de registros: {total_registros:,}")
    print(f"Cantidad de columnas: {total_columnas}")

    print("\nEstadísticas descriptivas (variables numéricas):")
    df.select("Sales", "Profit", "Quantity", "Shipping_Cost").describe().show()

    print("Variables más relevantes (correlación con Profit):")
    correlaciones = (
        df.select(
            F.corr("Sales", "Profit").alias("corr_sales_profit"),
            F.corr("Quantity", "Profit").alias("corr_qty_profit"),
            F.corr("Shipping_Cost", "Profit").alias("corr_ship_profit"),
        )
        .collect()[0]
    )
    for nombre, valor in correlaciones.asDict().items():
        print(f"  {nombre}: {valor:.4f}")

    print("\nTop 5 productos por ventas:")
    df.groupBy("Product").agg(F.sum("Sales").alias("total_sales")).orderBy(
        F.desc("total_sales")
    ).show(5)

    print("Distribución por región:")
    df.groupBy("Region").count().orderBy(F.desc("count")).show()

    return df


def guardar_resultados(df):
    df_pandas = df.toPandas()
    df_pandas.to_csv(OUTPUT_CSV, index=False)
    print(f"\nDatos limpios guardados en:\n  - {OUTPUT_CSV}")

    try:
        df.write.mode("overwrite").parquet(OUTPUT_PARQUET)
        print(f"  - {OUTPUT_PARQUET}")
    except Exception as exc:
        print(f"  (Parquet omitido en Windows sin HADOOP_HOME: {exc.__class__.__name__})")


def main():
    spark = crear_spark()
    spark.sparkContext.setLogLevel("WARN")

    df = cargar_datos(spark)
    df = limpiar_datos(df)
    df = analisis_inicial(df)
    guardar_resultados(df)

    spark.stop()
    print("\nProcesamiento PySpark completado.")


if __name__ == "__main__":
    main()
