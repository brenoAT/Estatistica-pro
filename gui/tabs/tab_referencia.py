"""
gui/tabs/tab_referencia.py
==========================
Aba 7 – Referência Rápida de Estatística
"""

import tkinter as tk
from tkinter import ttk

from gui.theme import C, FONT_H3, FONT_SMALL, FONT_MONO
from gui.theme import Card, SectionLabel

REFERENCIAS = [
    ("Média Aritmética (x̄)",
     "Soma de todos os valores dividida pela quantidade.",
     "x̄ = (x₁ + x₂ + ... + xₙ) / n"),
    ("Mediana",
     "Valor central quando os dados estão ordenados. Se n é par, é a média dos dois centrais.",
     "Ordenar → elemento central"),
    ("Moda",
     "Valor(es) que aparecem com maior frequência. Pode haver mais de uma moda.",
     "Moda = valor(es) mais frequente(s)"),
    ("Variância (s²)",
     "Média dos quadrados dos desvios em relação à média (amostral).",
     "s² = Σ(xᵢ − x̄)² / (n−1)"),
    ("Desvio Padrão (s)",
     "Raiz quadrada da variância. Mesma unidade dos dados originais.",
     "s = √s²"),
    ("Amplitude Total",
     "Diferença entre o maior e o menor valor do conjunto.",
     "A = Xmáx − Xmín"),
    ("Coeficiente de Variação (CV)",
     "Dispersão relativa em %. Permite comparar variabilidade entre conjuntos diferentes.",
     "CV = (s / x̄) × 100%"),
    ("Distribuição de Frequências",
     "Tabela que mostra a frequência de cada valor ou classe nos dados.",
     "Frequência = número de vezes que um valor aparece"),
    ("Tabela Primitiva",
     "Lista original dos dados brutos, sem ordenação ou agrupamento.",
     "Útil para visualizar os dados antes de qualquer processamento"),
    ("ROL (Rol Ordenado)",
     "Lista dos dados organizados em ordem crescente ou decrescente.",
     "Facilita o cálculo de medidas descritivas e a localização de quartis"),
    ("Variável Quantitativa Discreta",
     "Assume valores inteiros e contáveis. Ex: número de filhos, quantidade de erros.",
     "Contagem → valores inteiros"),
    ("Variável Quantitativa Contínua",
     "Pode assumir qualquer valor num intervalo. Ex: altura, temperatura, peso.",
     "Medição → qualquer valor real"),
    ("Variável Qualitativa Nominal",
     "Categorias sem ordem natural entre si. Ex: cor dos olhos, estado civil.",
     "Sem hierarquia → apenas nomes"),
    ("Variável Qualitativa Ordinal",
     "Categorias com ordem natural definida. Ex: nível de escolaridade, grau de satisfação.",
     "Com hierarquia → ordem importa"),
]


class TabReferencia(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=C["bg"])
        self._build()

    def _build(self):
        canvas = tk.Canvas(self, bg=C["bg"], highlightthickness=0)
        sb     = ttk.Scrollbar(self, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        inner = tk.Frame(canvas, bg=C["bg"])
        win   = canvas.create_window((0, 0), window=inner, anchor="nw")

        inner.bind("<Configure>",
                   lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>",
                    lambda e: canvas.itemconfig(win, width=e.width))
        canvas.bind_all("<MouseWheel>",
                        lambda e: canvas.yview_scroll(-1 * (e.delta // 120), "units"))

        SectionLabel(inner, "📚  Referência Rápida de Estatística").pack(
            anchor="w", padx=18, pady=(18, 8))

        for title, desc, formula in REFERENCIAS:
            card = Card(inner)
            card.pack(fill="x", padx=18, pady=5)
            tk.Label(card, text=title, bg=C["card"], fg=C["accent"],
                     font=FONT_H3).pack(anchor="w", padx=14, pady=(10, 2))
            tk.Label(card, text=desc, bg=C["card"], fg=C["text"],
                     font=FONT_SMALL, wraplength=900,
                     justify="left").pack(anchor="w", padx=14)
            tk.Label(card, text=formula, bg=C["card"], fg=C["accent3"],
                     font=FONT_MONO).pack(anchor="w", padx=14, pady=(2, 10))
