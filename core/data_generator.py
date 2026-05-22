"""
core/data_generator.py
======================
Geração de dados aleatórios com diferentes distribuições.
Sem dependências de GUI.
"""

import random
import numpy as np


def generate(dist: str, n: int, params: dict, seed: bool = False) -> list:
    """
    Gera n valores aleatórios conforme a distribuição solicitada.

    Parameters
    ----------
    dist   : nome da distribuição (ver DISTRIBUTIONS)
    n      : quantidade de valores
    params : dicionário de parâmetros específicos da distribuição
    seed   : se True, usa semente fixa 42 para reprodutibilidade
    """
    if seed:
        random.seed(42)
        np.random.seed(42)

    generators = {
        "Normal":                 _normal,
        "Uniforme":               _uniforme,
        "Binomial":               _binomial,
        "Exponencial":            _exponencial,
        "Poisson":                _poisson,
        "Notas de Alunos (0-10)": _notas,
    }

    if dist not in generators:
        raise ValueError(f"Distribuição desconhecida: {dist}")

    return generators[dist](n, params)


def _normal(n, p):
    mu, sigma = float(p["media"]), float(p["desvio"])
    return [round(random.gauss(mu, sigma), 2) for _ in range(n)]


def _uniforme(n, p):
    mn, mx = float(p["min"]), float(p["max"])
    return [round(random.uniform(mn, mx), 2) for _ in range(n)]


def _binomial(n, p):
    trials, prob = int(p["n"]), float(p["p"])
    return [int(np.random.binomial(trials, prob)) for _ in range(n)]


def _exponencial(n, p):
    lam = float(p["lam"])
    return [round(random.expovariate(lam), 3) for _ in range(n)]


def _poisson(n, p):
    lam = float(p["lam"])
    return [int(np.random.poisson(lam)) for _ in range(n)]


def _notas(n, p):
    mu    = float(p["media"])
    sigma = max(0.5, (10 - mu) / 3)
    return [max(0.0, min(10.0, round(random.gauss(mu, sigma), 1))) for _ in range(n)]


# Metadados para a GUI (label, chave, valor padrão)
DISTRIBUTIONS = {
    "Normal": [
        ("media",  "Média (μ):",          "50"),
        ("desvio", "Desvio padrão (σ):",  "10"),
    ],
    "Uniforme": [
        ("min", "Mínimo:", "0"),
        ("max", "Máximo:", "100"),
    ],
    "Binomial": [
        ("n", "n (tentativas):",    "10"),
        ("p", "p (probabilidade):", "0.5"),
    ],
    "Exponencial": [
        ("lam", "λ (taxa):", "1.0"),
    ],
    "Poisson": [
        ("lam", "λ (média):", "5"),
    ],
    "Notas de Alunos (0-10)": [
        ("media", "Média esperada:", "6.5"),
    ],
}
