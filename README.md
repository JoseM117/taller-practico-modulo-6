# Taller práctico: calidad continua en el registro de gastos

Registro de gastos personales de la sesión 3. El taller usa Python 3.12 y no requiere
Docker ni un servicio externo para ejecutar las pruebas.

## Ejecutar en Windows (PowerShell)

Desde esta carpeta:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt -r requirements-dev.txt
.\.venv\Scripts\python.exe ci_local.py
```

`ci_local.py` ejecuta las cinco compuertas y devuelve un código distinto de cero si
alguna falla. GitHub Actions ejecuta los mismos pasos en cada `push` y `pull_request`.

La variable de entorno `API_TOKEN` solo se necesita si se utiliza el servicio externo
de reportes. Para las pruebas se puede dejar sin definir.

Consulta [INFORME.md](INFORME.md) para ver los hallazgos, las correcciones y los resultados.
