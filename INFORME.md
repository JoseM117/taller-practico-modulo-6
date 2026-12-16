# Taller práctico: calidad continua en el registro de gastos

**Objetivo:** llevar a verde las cinco compuertas del proyecto `gastos.py` de la sesión 3.

## Hallazgos y correcciones

| Herramienta | Hallazgo | Corrección aplicada y justificación |
| --- | --- | --- |
| Ruff | [F401](https://docs.astral.sh/ruff/rules/unused-import/): se importaba `sys` sin usarlo. | Eliminé la importación de `gastos.py`. No participaba en ninguna operación. |
| Ruff | [E712](https://docs.astral.sh/ruff/rules/true-false-comparison/): se comparaba un booleano con `== True`. | Devolví directamente `total > presupuesto`. Sigue siendo `False` cuando el total es igual al presupuesto. |
| Ruff | [E722](https://docs.astral.sh/ruff/rules/bare-except/): `except:` capturaba cualquier excepción. | Limité la captura a `JSONDecodeError` y `TypeError`. Una entrada inválida devuelve `[]` sin ocultar errores ajenos a la lectura. |
| Pytest + pytest-cov | La cobertura inicial fue **51,43 %**, por debajo del **80 %** exigido. | Agregué pruebas parametrizadas de montos no positivos, presupuesto por encima, por debajo y en el límite, y entradas JSON inválidas o que no son listas. También verifiqué el orden de las categorías, la importación válida y el formato del código de reporte. |
| Pytest · rendimiento | `list.count` recorría las categorías por cada gasto. La prueba de 20.000 gastos falló: **5,25 s** frente a un límite de **0,5 s**. | Usé `Counter` para contar en una pasada y luego ordené las categorías que alcanzan el mínimo. Se conservan el umbral, el orden y la unicidad del resultado. Los datos, el límite y las comprobaciones de la prueba original quedaron intactos. |
| Bandit | **B105:** token escrito en el código. Se podía leer al acceder al archivo o su historial. | Obtuve el token de `API_TOKEN` en el entorno, sin un valor secreto por defecto. Las pruebas no requieren ese token. |
| Bandit | **B307:** `eval` ejecutaba el texto recibido como código. | Lo reemplacé por `json.loads` y validé que el resultado sea una lista, que es el formato esperado por el importador. |
| Bandit | **B311:** `random.randint` utiliza un generador predecible para identificadores. | Usé `secrets.randbelow` y mantuve el intervalo original de 100.000 a 999.999, sin ceros iniciales. |
| pip-audit | Jinja2 `3.1.2` generó 10 resultados con 5 identificadores distintos en la ejecución inicial. | Fijé Jinja2 en `3.1.6` y repetí la auditoría sobre `requirements.txt`. |
| GitHub Actions | El flujo solo ejecutaba Ruff; faltaban las otras cuatro compuertas. | Completé `.github/workflows/ci.yml` en el orden del enunciado. El umbral del 80 % se aplica desde `pyproject.toml`, también en CI. |

## Verificación local

Ejecuté `python ci_local.py` con Python 3.12 en Windows. El script ejecuta las cinco
compuertas. La ejecución final salió con código **0**: **13 pruebas funcionales**,
**100 % de cobertura de líneas** y **1 prueba de rendimiento** aprobada. Ruff y
Bandit no reportaron hallazgos; pip-audit indicó `No known vulnerabilities found`.

En una medición adicional con los mismos 20.000 gastos, la función optimizada tardó
aproximadamente **0,0038 s** y devolvió las **2.000 categorías en el orden esperado**.
La duración puede variar entre equipos.

### Capturas de la salida de `ci_local.py`

Las imágenes reproducen fragmentos de la salida real del comando.

**Antes de los cambios**

![Resumen inicial: las cinco compuertas fallaron](evidencias/ci-local-inicial.png)

**Después de los cambios**

![Resultados finales de cobertura y resumen de las cinco compuertas](evidencias/ci-local-final.png)

## Verificación en GitHub Actions

El flujo `CI calidad` ejecutó las cinco compuertas correctamente en Linux con Python 3.12.
La evidencia corresponde a la [ejecución del commit `44297ac`](https://github.com/JoseM117/taller-practico-modulo-6/actions/runs/49911880592).
El enlace requiere acceso al repositorio privado.

![Cinco pasos aprobados en GitHub Actions, según la salida de gh run view](evidencias/github-actions.png)
