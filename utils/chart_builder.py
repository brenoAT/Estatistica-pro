"""
utils/chart_builder.py
======================
Toda a lógica de renderização dos gráficos com Matplotlib.
Recebe dados puros e uma Figure; devolve a Figure pronta para ser desenhada.
Sem dependências de GUI (tkinter).
"""

import math
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from core.stats import calc_stats, fmt

CHART_BG = "#12141E"

_C = {
    "bg":      "#0F1117",
    "card":    "#22263A",
    "accent":  "#4ECDC4",
    "accent2": "#FF6B6B",
    "accent3": "#FFE66D",
    "text":    "#E8EAF0",
    "muted":   "#6B7280",
    "border":  "#2D3148",
    "success": "#56CFB2",
    "warning": "#F9A825",
}

PALETA = [
    _C["accent"], _C["accent2"], _C["accent3"],
    _C["success"], _C["warning"],
]


def _style_ax(ax):
    ax.tick_params(colors=_C["muted"])
    ax.spines["bottom"].set_color(_C["border"])
    ax.spines["left"].set_color(_C["border"])
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


# ── Gráficos customizados (aba Gráficos) ──────────────────────────────────────

def plot_custom(fig: Figure, graph_type: str, labels: list,
                values: list, title: str, xlabel: str, ylabel: str) -> Figure:
    """
    Renderiza gráfico customizado do usuário.
    graph_type: "Barras Simples" | "Linhas" | "Pizza" | "Dispersão"
    """
    fig.clear()
    ax = fig.add_subplot(111, facecolor=CHART_BG)
    paleta_ext = PALETA * 10

    if graph_type == "Barras Simples":
        bars = ax.bar(labels, values, edgecolor=_C["bg"], alpha=0.85)
        for i, bar in enumerate(bars):
            bar.set_facecolor(paleta_ext[i])
            ax.text(bar.get_x() + bar.get_width() / 2,
                    bar.get_height() + 0.5,
                    fmt(values[i], 1),
                    ha="center", va="bottom", color=_C["text"], fontsize=9)

    elif graph_type == "Linhas":
        ax.plot(labels, values, marker="o", linewidth=2.5, markersize=8,
                color=_C["accent"],
                markerfacecolor=_C["accent3"],
                markeredgecolor=_C["accent"])
        ax.fill_between(range(len(labels)), values, alpha=0.2, color=_C["accent"])

    elif graph_type == "Pizza":
        colors = [paleta_ext[i] for i in range(len(labels))]
        wedges, texts, autotexts = ax.pie(
            values, labels=labels, autopct="%1.1f%%",
            colors=colors, startangle=90,
            textprops={"fontsize": 11, "color": _C["text"], "weight": "bold"},
            pctdistance=0.75, labeldistance=1.15,
        )
        for text in texts:
            text.set_fontsize(11)
            text.set_color(_C["text"])
            text.set_fontweight("bold")
        for autotext in autotexts:
            autotext.set_color(_C["bg"])
            autotext.set_fontsize(10)
            autotext.set_fontweight("bold")
        ax.set_title(title, color=_C["text"], fontsize=14, pad=20)
        fig.tight_layout()
        return fig

    elif graph_type == "Dispersão":
        ax.scatter(range(len(labels)), values, s=100,
                   color=_C["accent"], edgecolors=_C["accent3"],
                   alpha=0.8, zorder=3)
        span = (max(values) - min(values)) * 0.03 if len(values) > 1 else 1
        for i, (x, y) in enumerate(zip(range(len(labels)), values)):
            ax.text(x, y + span, labels[i],
                    ha="center", fontsize=8, color=_C["muted"])

    ax.set_title(title,   color=_C["text"], fontsize=14)
    ax.set_xlabel(xlabel, color=_C["muted"])
    ax.set_ylabel(ylabel, color=_C["muted"])
    plt.setp(ax.xaxis.get_majorticklabels(), rotation=45, ha="right")
    _style_ax(ax)
    fig.tight_layout()
    return fig
