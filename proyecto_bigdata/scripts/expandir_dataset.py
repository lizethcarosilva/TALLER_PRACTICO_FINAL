"""
Genera dataset de 500k+ registros a partir de ventas_100k.csv
(requisito mínimo del taller: 500.000 registros).
"""
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parents[1]
INPUT = BASE / "data" / "ventas_100k.csv"
OUTPUT = BASE / "data" / "ventas_500k.csv"

REPLICAS = 5  # 100k x 5 = 500k


def main():
    df = pd.read_csv(INPUT)
    partes = []
    for i in range(REPLICAS):
        copia = df.copy()
        copia["Order_ID"] = copia["Order_ID"] + i * len(df)
        partes.append(copia)
    resultado = pd.concat(partes, ignore_index=True)
    resultado.to_csv(OUTPUT, index=False)
    print(f"Dataset generado: {len(resultado):,} registros -> {OUTPUT}")


if __name__ == "__main__":
    main()
