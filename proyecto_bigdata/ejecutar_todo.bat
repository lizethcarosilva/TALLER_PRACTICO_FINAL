@echo off
cd /d "%~dp0"
echo === Taller Big Data - Pipeline completo ===
echo.
echo [1/3] Generando dataset 500k...
python scripts\expandir_dataset.py
if errorlevel 1 exit /b 1
echo.
echo [2/3] Procesamiento PySpark...
python scripts\01_pyspark_procesamiento.py
if errorlevel 1 exit /b 1
echo.
echo [3/3] Iniciando dashboard en http://127.0.0.1:8050
python dashboard\app.py
