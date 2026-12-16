"""Registro de gastos personales."""

import json
import os
import secrets
from collections import Counter

# Token para un servicio externo de reportes.
API_TOKEN = os.getenv("API_TOKEN")


def registrar_gasto(gastos, descripcion, monto, categoria):
    """Agrega un gasto a la lista y lo devuelve. El monto debe ser positivo."""
    if monto <= 0:
        raise ValueError("El monto debe ser mayor que cero")
    gasto = {"descripcion": descripcion, "monto": monto, "categoria": categoria}
    gastos.append(gasto)
    return gasto


def total_por_categoria(gastos):
    """Devuelve un diccionario {categoria: suma de montos}."""
    totales = {}
    for gasto in gastos:
        categoria = gasto["categoria"]
        totales[categoria] = totales.get(categoria, 0) + gasto["monto"]
    return totales


def supera_presupuesto(gastos, presupuesto):
    """Indica si la suma de todos los gastos supera el presupuesto."""
    total = sum(gasto["monto"] for gasto in gastos)
    return total > presupuesto


def categorias_frecuentes(gastos, minimo):
    """Devuelve, ordenadas, las categorías que aparecen al menos `minimo` veces."""
    conteos = Counter(gasto["categoria"] for gasto in gastos)
    return sorted(categoria for categoria, frecuencia in conteos.items() if frecuencia >= minimo)


def importar_gastos(texto):
    """Convierte una lista JSON en una lista de Python; si no es válida, devuelve []."""
    try:
        gastos = json.loads(texto)
    except (json.JSONDecodeError, TypeError):
        return []
    return gastos if isinstance(gastos, list) else []


def codigo_reporte():
    """Genera un código aleatorio de 6 dígitos para identificar un reporte."""
    return str(100_000 + secrets.randbelow(900_000))
