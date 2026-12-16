# Taller práctico: calidad continua en el registro de gastos

**Objetivo:** verificar que el proyecto `gastos.py` supera las cinco compuertas de calidad de la sesión 3.

## 1. Resultados del enunciado original

La ejecución de `python ci_local.py` con Python 3.12 en Windows terminó con código **1**:
fallaron las cinco compuertas. Las capturas de PowerShell presentan los mensajes en el orden
en que se ejecutaron las herramientas. En la salida de Bandit se oculta el valor del token de ejemplo.

### Ruff · primera parte

![PowerShell: inicio del análisis estático y hallazgos F401 y E712](evidencias/powershell-ruff-1.png)

### Ruff · segunda parte

![PowerShell: continuación del análisis estático, hallazgo E722 y total de errores](evidencias/powershell-ruff-2.png)

### Pytest-cov · cobertura inferior al mínimo

![PowerShell: cobertura de 51,43 % frente al mínimo de 80 %](evidencias/powershell-cobertura-1.png)

### Pytest · prueba de rendimiento

![PowerShell: prueba fallida por superar el límite de medio segundo](evidencias/powershell-rendimiento-1.png)

### Bandit · primera parte

![PowerShell: hallazgos B105, B307 e inicio de B311](evidencias/powershell-bandit-1.png)

### Bandit · segunda parte

![PowerShell: continuación del hallazgo B311 y resumen de Bandit](evidencias/powershell-bandit-2.png)

### pip-audit · auditoría de dependencias

![PowerShell: avisos de seguridad sobre Jinja2 3.1.2](evidencias/powershell-pip-audit-1.png)

### Resumen de la ejecución inicial

![PowerShell: resumen inicial con las cinco compuertas en falla](evidencias/powershell-resumen-1.png)

## 2. Hallazgos y correcciones

| Herramienta | Hallazgo | Corrección aplicada y justificación |
| --- | --- | --- |
| Ruff | [F401](https://docs.astral.sh/ruff/rules/unused-import/): importación de `sys` sin uso. | Se eliminó la importación de `gastos.py` porque no participaba en ninguna operación. |
| Ruff | [E712](https://docs.astral.sh/ruff/rules/true-false-comparison/): comparación de un booleano con `== True`. | La función devuelve directamente `total > presupuesto`. Si el total es igual al presupuesto, el resultado sigue siendo `False`. |
| Ruff | [E722](https://docs.astral.sh/ruff/rules/bare-except/): `except:` capturaba cualquier excepción. | La captura se limitó a `JSONDecodeError` y `TypeError`. Una entrada inválida devuelve `[]` sin ocultar errores ajenos a la lectura. |
| Pytest + pytest-cov | Cobertura inicial de **51,43 %**, inferior al **80 %** exigido. | Se agregaron pruebas de montos no positivos, de los límites del presupuesto, de categorías frecuentes ordenadas, de JSON válido e inválido y del formato del código de reporte. |
| Pytest · rendimiento | `list.count` recorría las categorías por cada gasto. La prueba de 20.000 gastos tomó **5,13 s**, por encima del límite de **0,5 s**. | `Counter` cuenta las categorías en una pasada; luego se filtran y ordenan. Se conservaron el orden, la unicidad y el umbral. La prueba mantuvo sus datos, límite y comprobaciones originales. |
| Bandit | **B105:** token escrito en el código y visible al consultar el archivo. | El token se obtiene de la variable de entorno `API_TOKEN`, sin un valor secreto por defecto. Las pruebas no requieren el token. |
| Bandit | **B307:** `eval` interpretaba el texto recibido como código. | Se sustituyó por `json.loads` y se comprobó que el resultado sea una lista, el formato esperado por el importador. |
| Bandit | **B311:** `random.randint` utilizaba un generador predecible. | Se sustituyó por `secrets.randbelow` y se mantuvo el intervalo de 100.000 a 999.999, sin ceros iniciales. |
| pip-audit | Jinja2 `3.1.2` generó 10 resultados con 5 identificadores distintos. | Se actualizó Jinja2 a `3.1.6`. La auditoría final de `requirements.txt` no reportó vulnerabilidades conocidas. |
| GitHub Actions | El flujo solo ejecutaba Ruff. | Se completaron las cinco compuertas en `.github/workflows/ci.yml`. El umbral de cobertura del 80 % se aplica desde `pyproject.toml`. |

## 3. Resultados de la versión corregida

`python ci_local.py` terminó con código **0**. Se aprobaron **13 pruebas funcionales**, se obtuvo
**100 % de cobertura de líneas** y pasó la **prueba de rendimiento**. En una medición adicional con
20.000 gastos, la función optimizada tardó aproximadamente **0,0038 s** y devolvió las 2.000 categorías
en el orden esperado. Las capturas muestran la salida de la ejecución final en PowerShell.

### Ruff y cobertura

![PowerShell: Ruff sin errores y 100 % de cobertura](evidencias/powershell-corregido-1.png)

### Rendimiento, seguridad y resumen

![PowerShell: rendimiento aprobado, auditoría sin avisos y resumen de las cinco compuertas en verde](evidencias/powershell-corregido-2.png)

## 4. Verificación en GitHub Actions

El flujo `CI calidad` aprobó las cinco compuertas en Linux con Python 3.12.
La captura de PowerShell muestra el estado de la [ejecución del commit `7e88c59`](https://github.com/JoseM117/taller-practico-modulo-6/actions/runs/49912132894),
consultado con `gh run view`. El enlace requiere acceso al repositorio privado.

![PowerShell: ejecución exitosa en GitHub Actions](evidencias/powershell-github-1.png)
