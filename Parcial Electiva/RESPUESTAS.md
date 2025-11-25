# RESPUESTAS

## Parte 1 — Estrategia

- Diferencia entre CI y CD:
  - CI (Integración Continua) automatiza la validación de cambios: lint, build, pruebas y cobertura en cada commit/PR. Detecta errores temprano y asegura calidad.
  - CD (Entrega/Despliegue Continuo) automatiza la entrega o despliegue después de CI. Con CD se publica o deja listo para publicar de forma segura tras pasar CI.

- Selecciones y justificación:
  - Lenguaje: Python. Permite implementar utilidades rápidas y cuenta con ecosistema sólido para pruebas, lint y cobertura.
  - Linter: `isort` (orden de imports) y `pylint` (calidad estática). `pylint` da reglas amplias y un score; `isort` mantiene imports consistentes.
  - Cobertura: `coverage.py`. Es el estándar de facto en Python, integra con `pytest`, genera `xml` y soporta umbral con `--fail-under`.

- Umbral mínimo de cobertura: 85%.
  - Justificación: balancea exigencia y pragmatismo; por encima de 80% cubre la mayor parte de lógica crítica, 85% fuerza buenas prácticas sin bloquear por casos muy puntuales.

## Parte 2 — Workflow CI/CD

El workflow está en `.github/workflows/ci-quality.yml`.

- Activación:
  - `on.push` y `on.pull_request` (`.github/workflows/ci-quality.yml:3-6`).

- Pasos principales del job `quality`:
  - Checkout (`.github/workflows/ci-quality.yml:11-13`).
  - Setup Python 3.12 (`.github/workflows/ci-quality.yml:14-18`).
  - Instalar dependencias (`.github/workflows/ci-quality.yml:19-23`).
  - Linter imports (isort) (`.github/workflows/ci-quality.yml:24-26`).
  - Linter código (pylint) (`.github/workflows/ci-quality.yml:27-29`).
  - Build (compileall) (`.github/workflows/ci-quality.yml:30-32`).
  - Pruebas con cobertura y reporte XML (`.github/workflows/ci-quality.yml:33-37`).
  - Validación de umbral de cobertura 85% (`.github/workflows/ci-quality.yml:38-39`).

- Política de fallo:
  - Cualquier paso que termine con código de salida distinto de cero detiene el run y marca el workflow como fallido (por diseño de GitHub Actions).

## Parte 3 — Uso de `nektos/act`

- Qué hace `act`:
  - Ejecuta los workflows de GitHub Actions localmente usando contenedores Docker, reproduciendo los mismos pasos definidos en YAML.

- Requisitos:
  - Docker instalado y corriendo.
  - `act` instalado.

- Comando para ejecutar el workflow localmente:
  - Ejecutar todos los jobs: `act`
  - Ejecutar solo el job `quality`: `act -j quality`
  - Mapear imagen si `ubuntu-latest` no está disponible localmente: `act -P ubuntu-latest=ghcr.io/catthehacker/ubuntu:act-latest`

## Parte 4 — Validación y logs

- Identificar fallos en logs:
  - Linter `isort`: muestra archivos con imports desordenados y finaliza con error. El paso "Lint imports (isort)" se marca en rojo.
  - Linter `pylint`: lista mensajes con códigos (E/W/C/R) y da un score; cualquier mensaje configurado como fatal hace que el paso falle.
  - Pruebas (`pytest`): aparecen `F` y un resumen con el traceback; el paso "Run tests with coverage" falla si hay fallos.
  - Cobertura (`coverage report --fail-under=85`): si el total es menor a 85%, el comando devuelve error y el paso "Enforce coverage threshold" se marca en rojo.

- Generar un run fallido y uno exitoso:
  - Run exitoso: tal como está el repositorio, tras instalar dependencias, los linters pasan, las pruebas pasan y la cobertura total es 100%.
  - Run fallido (ejemplos para reproducir):
    1. Bajar cobertura dejando código sin probar o agregando una función sin test y modificar pruebas para no ejecutarla; si el total cae por debajo del 85%, falla el paso de umbral.
    2. Introducir un error en una prueba (por ejemplo, cambiar una aserción) para provocar fallos de `pytest`.
    3. Desordenar imports en un archivo para que falle `isort`.
  - Ejecutar con `act` y tomar las capturas de consola mostrando el paso que falla (rojo) frente al exitoso (verde).

- Diferencia entre run fallido y exitoso:
  - Exitoso: todos los pasos terminan con código 0; en GitHub Actions se ven check marks verdes y el workflow con estado "success".
  - Fallido: al menos un paso retorna código distinto de cero; el run se detiene y el estado final es "failure" con el detalle del paso que falló.

## Anexos (cómo reproducir localmente)

- Comandos locales útiles (PowerShell):
  - Linters: `./venv/Scripts/isort.exe --check-only textutils tests` y `./venv/Scripts/pylint.exe textutils tests`
  - Pruebas: `./venv/Scripts/python.exe -m pytest -q`
  - Cobertura: `./venv/Scripts/python.exe -m coverage run -m pytest -q` y `./venv/Scripts/python.exe -m coverage report`