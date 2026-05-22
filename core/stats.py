"""
core/stats.py
=============
Toda a lógica matemática e estatística da aplicação.
Sem dependências de GUI — testável de forma isolada.
"""

import statistics
from collections import Counter
import numpy as np


# ── Parsing ───────────────────────────────────────────────────────────────────

def parse_numeric(raw: str) -> list:
    """Converte texto bruto em lista de floats, ignorando tokens inválidos."""
    tokens = raw.replace(",", " ").replace(";", " ").split()
    result = []
    for t in tokens:
        try:
            result.append(float(t))
        except ValueError:
            pass
    return result


def parse_categorical(raw: str) -> list:
    """Converte texto bruto em lista de categorias (strings)."""
    items = raw.replace(",", "\n").replace(";", "\n").split("\n")
    return [item.strip() for item in items if item.strip()]


# ── Descritivas ───────────────────────────────────────────────────────────────

def calc_stats(data: list) -> dict:
    """Calcula todas as estatísticas descritivas de um conjunto de dados."""
    n = len(data)
    if n == 0:
        return {}

    mean   = statistics.mean(data)
    median = statistics.median(data)

    try:
        mode_v = statistics.mode(data)
    except statistics.StatisticsError:
        mode_v = "multimodal"

    variance   = statistics.variance(data) if n > 1 else 0.0
    std_dev    = statistics.stdev(data)    if n > 1 else 0.0
    data_range = max(data) - min(data)
    q1  = float(np.percentile(data, 25))
    q3  = float(np.percentile(data, 75))
    iqr = q3 - q1
    cv  = (std_dev / mean * 100) if mean != 0 else 0.0

    skew = 0.0
    if std_dev > 0 and n > 2:
        skew = (n / ((n - 1) * (n - 2))) * sum(
            ((x - mean) / std_dev) ** 3 for x in data
        )

    return {
        "n":        n,
        "mean":     mean,
        "median":   median,
        "mode":     mode_v,
        "variance": variance,
        "std_dev":  std_dev,
        "range":    data_range,
        "min":      min(data),
        "max":      max(data),
        "q1":       q1,
        "q3":       q3,
        "iqr":      iqr,
        "cv":       cv,
        "skew":     skew,
        "sum":      sum(data),
    }


def interpret_stats(s: dict) -> list:
    """Gera lista de frases interpretativas a partir do dicionário de stats."""
    out = []
    out.append(
        f"O conjunto possui {s['n']} valores com média {fmt(s['mean'], 2)}"
        f" e mediana {fmt(s['median'], 2)}."
    )
    diff = s["mean"] - s["median"]
    if abs(diff) < 0.5:
        out.append("Média ≈ Mediana → distribuição aproximadamente simétrica.")
    elif diff > 0:
        out.append("Média > Mediana → possível assimetria positiva (cauda à direita).")
    else:
        out.append("Média < Mediana → possível assimetria negativa (cauda à esquerda).")

    cv = s["cv"]
    if cv < 15:
        out.append(f"CV = {fmt(cv, 1)}% → baixa dispersão relativa (dados homogêneos).")
    elif cv < 30:
        out.append(f"CV = {fmt(cv, 1)}% → dispersão moderada.")
    else:
        out.append(f"CV = {fmt(cv, 1)}% → alta dispersão relativa (dados heterogêneos).")

    return out


# ── Tabelas ───────────────────────────────────────────────────────────────────

def build_freq_table(data: list) -> list:
    """Tabela de frequência simples (sem intervalos)."""
    freq_dict = Counter([round(v, 1) for v in data])
    sorted_items = sorted(freq_dict.items())
    total = sum(freq_dict.values())
    cumulative = 0
    rows = []
    for val, freq in sorted_items:
        cumulative += freq
        rows.append({
            "valor":     val,
            "freq":      freq,
            "freq_rel":  round(freq / total * 100, 2),
            "freq_acum": cumulative,
        })
    return rows


def build_freq_table_intervals(data: list, n_intervals: int) -> list:
    """Tabela de frequência com intervalos de classe."""
    min_val = min(data)
    max_val = max(data)
    width   = (max_val - min_val) / n_intervals
    total   = len(data)
    cumulative = 0
    rows = []
    for i in range(n_intervals):
        start = min_val + i * width
        end   = start + width
        if i < n_intervals - 1:
            freq = sum(1 for v in data if start <= v < end)
        else:
            freq = sum(1 for v in data if start <= v <= end)
        cumulative += freq
        rows.append({
            "intervalo":   f"[{fmt(start, 1)}, {fmt(end, 1)})",
            "freq":        freq,
            "freq_rel":    round(freq / total * 100, 2),
            "freq_acum":   cumulative,
            "ponto_medio": round((start + end) / 2, 2),
        })
    return rows


# ── Formatação ────────────────────────────────────────────────────────────────

def fmt(v, decimals: int = 4) -> str:
    if isinstance(v, float):
        return f"{v:.{decimals}f}"
    return str(v)
