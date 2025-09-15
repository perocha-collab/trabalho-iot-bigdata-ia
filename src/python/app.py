"""API simples para expor últimos eventos do mock de IoT.
Execute:
    uvicorn src.python.app:app --reload --port 8000
"""
from __future__ import annotations
import csv
import pathlib
from typing import List, Dict, Any, Optional

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

# Caminho do CSV (fica ao lado deste arquivo)
DATA = pathlib.Path(__file__).resolve().parent / "mock_data.csv"

app = FastAPI(title="Smart Factory Mock API", version="1.0.0")

# (opcional) liberar acesso de navegador/extensões
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}

def _read_events() -> List[Dict[str, Any]]:
    if not DATA.exists():
        raise HTTPException(status_code=404, detail="mock_data.csv não encontrado. Rode ingestor.py antes.")
    with open(DATA, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    # converter tipos
    for r in rows:
        r["vibracao_g"] = float(r["vibracao_g"])
        r["temperatura_c"] = float(r["temperatura_c"])
        r["corrente_a"] = float(r["corrente_a"])
    return rows

@app.get("/events")
def events(
    limit: int = Query(50, ge=1, le=1000),
    pretty: bool = Query(False, description="Indenta o JSON se true"),
):
    """
    Retorna os últimos `limit` eventos (mais recentes primeiro).
    Use `?pretty=true` para resposta indentada no navegador.
    """
    rows = _read_events()
    # últimos N, invertendo para mais recentes primeiro
    items = rows[-limit:][::-1]
    content = {"count": len(items), "items": items}
    if pretty:
        return JSONResponse(content=content, indent=2)
    return content

@app.get("/latest")
def latest():
    """Retorna apenas o evento mais recente."""
    rows = _read_events()
    if not rows:
        return {"item": None}
    return rows[-1]

@app.get("/metrics")
def metrics(
    last_n: int = Query(500, ge=1, le=10000, description="Quantidade de amostras para cálculo"),
):
    """
    Métricas simples das últimas N amostras.
    """
    import statistics as st

    rows = _read_events()
    items = rows[-last_n:] if len(rows) > last_n else rows

    if not items:
        return {"count": 0, "means": None, "mins": None, "maxs": None}

    vib = [r["vibracao_g"] for r in items]
    temp = [r["temperatura_c"] for r in items]
    corr = [r["corrente_a"] for r in items]

    return {
        "count": len(items),
        "means": {"vibracao_g": st.fmean(vib), "temperatura_c": st.fmean(temp), "corrente_a": st.fmean(corr)},
        "mins": {"vibracao_g": min(vib), "temperatura_c": min(temp), "corrente_a": min(corr)},
        "maxs": {"vibracao_g": max(vib), "temperatura_c": max(temp), "corrente_a": max(corr)},
    }
