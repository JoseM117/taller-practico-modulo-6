"""CI local: ejecuta en su computador los mismos pasos que el pipeline de GitHub Actions.

Uso:  python ci_local.py
Cada paso es una "compuerta de calidad" (quality gate). Al final se muestra un
resumen; si algún paso falla, el programa termina con código 1, igual que un CI.
"""
import subprocess  # nosec B404 - se usa solo para lanzar herramientas conocidas
import sys

# (nombre del paso, comando). sys.executable garantiza que se use el mismo Python.
PASOS = [
    ("1. Análisis estático (ruff)", [sys.executable, "-m", "ruff", "check", "."]),
    ("2. Pruebas + cobertura >= 80 %", [sys.executable, "-m", "pytest", "-m", "not rendimiento",
                                        "--cov=gastos", "--cov-report=term-missing"]),
    ("3. Rendimiento", [sys.executable, "-m", "pytest", "-m", "rendimiento"]),
    ("4. Seguridad del código (bandit)", [sys.executable, "-m", "bandit", "-q", "gastos.py"]),
    ("5. Dependencias (pip-audit)", [sys.executable, "-m", "pip_audit", "-r", "requirements.txt"]),
]


def main():
    resultados = []
    for nombre, comando in PASOS:
        print(f"\n===== {nombre} =====", flush=True)
        # check=False: queremos ejecutar todos los pasos y resumir al final.
        proceso = subprocess.run(comando, check=False)  # nosec B603
        resultados.append((nombre, proceso.returncode == 0))

    print("\n===== RESUMEN DEL PIPELINE =====")
    for nombre, ok in resultados:
        print(f"  [{'OK' if ok else 'FALLA'}] {nombre}")
    sys.exit(0 if all(ok for _, ok in resultados) else 1)


if __name__ == "__main__":
    main()
