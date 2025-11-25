# Proyecto CI/CD de Calidad (Python)

Este repositorio implementa un pipeline de CI con linter, pruebas unitarias, reporte de cobertura y build, ejecutable tanto en GitHub Actions como localmente con `nektos/act`.

## Qué incluye el pipeline

- Linter de imports (`isort`) y código (`pylint`).
- Pruebas unitarias con `pytest`.
- Cobertura de código con `coverage.py` y umbral mínimo del 85%.
- Compilación a bytecode (`python -m compileall`).
- Workflow YAML en `.github/workflows/ci-quality.yml` activado en `push` y `pull_request`.

## Requisitos

- Python 3.12.
- Entorno virtual (recomendado): `python -m venv venv`.
- Docker instalado y corriendo (para `act`).
- `nektos/act` instalado.

## Instalación y uso local (Windows)

1. Crear y activar el entorno virtual:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

2. Instalar dependencias:

   ```powershell
   pip install -r requirements.txt
   ```

3. Ejecutar linters, build, pruebas y cobertura manualmente:

   ```powershell
   .\venv\Scripts\isort.exe --check-only textutils tests
   .\venv\Scripts\pylint.exe textutils tests
   python -m compileall -q .
   python -m pytest -q
   python -m coverage run -m pytest -q
   python -m coverage report
   ```

## Ejecutar el workflow con `act`

`act` permite ejecutar los mismos pasos del workflow de GitHub Actions localmente usando contenedores Docker.

- Ejecutar todos los jobs:

  ```powershell
  act
  ```

- Ejecutar solo el job de calidad definido en `.github/workflows/ci-quality.yml`:

  ```powershell
  act -j quality
  ```

- Si necesitas mapear la imagen de `ubuntu-latest` (común en Windows):

  ```powershell
  act -P ubuntu-latest=ghcr.io/catthehacker/ubuntu:act-latest
  ```

## Estructura del proyecto

- `textutils/analytics.py`: funciones de utilidades de texto (tokenización, conteo, top N, anagramas, únicos).
- `tests/test_analytics.py`: pruebas unitarias.
- `.github/workflows/ci-quality.yml`: workflow de CI.
- `.pylintrc`: configuración del linter.
- `requirements.txt`: dependencias.

## Notas y solución de problemas

- En PowerShell, separa comandos en líneas diferentes (evita `&&`).
- Si `pylint` falla por reglas de formato, revisa mensajes y corrige el archivo indicado.
- Si la cobertura es menor a 85%, el paso `coverage report --fail-under=85` termina con error.