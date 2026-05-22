"""
gui/tabs/tab_stats.py
=====================
Aba 2 – Estatísticas Descritivas
"""

import tkinter as tk

from gui.theme import C, FONT_H2, FONT_H3, FONT_SMALL, FONT_MONO, FONT_BODY
from gui.theme import Card, SectionLabel
from core.stats import calc_stats, interpret_stats, fmt


class TabStats(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=C["bg"])
        self._placeholder()

    def _placeholder(self):
        tk.Label(
            self,
            text="Clique em 'Processar Dados' na aba Entrada para calcular as estatísticas.",
            bg=C["bg"], fg=C["muted"], font=FONT_BODY,
        ).pack(pady=20)

    def update(self, data: list):
        for w in self.winfo_children():
            w.destroy()

        if not data:
            self._placeholder()
            return

        s = calc_stats(data)
        SectionLabel(self, "🔢  Estatísticas Descritivas").pack(anchor="w", padx=18, pady=(10, 8))

        cols = tk.Frame(self, bg=C["bg"])
        cols.pack(fill="both", expand=True, padx=18)

        groups = [
            ("Medidas de Tendência Central", [
                ("Média (x̄)",   fmt(s["mean"])),
                ("Mediana",      fmt(s["median"])),
                ("Moda",         fmt(s["mode"]) if not isinstance(s["mode"], str) else s["mode"]),
                ("Soma",         fmt(s["sum"])),
            ]),
            ("Dispersão ou Variabilidade", [
                ("Amplitude Total",   fmt(s["range"])),
                ("Variância (s²)",    fmt(s["variance"])),
                ("Desvio Padrão (s)", fmt(s["std_dev"])),
                ("Coef. Variação",    fmt(s["cv"]) + " %"),
            ]),
        ]

        for title, rows in groups:
            card = Card(cols)
            card.pack(side="left", fill="both", expand=True, padx=6)
            tk.Label(card, text=title, bg=C["card"], fg=C["accent"],
                     font=FONT_H3).pack(anchor="w", padx=14, pady=(12, 6))
            for label, value in rows:
                row = tk.Frame(card, bg=C["card"])
                row.pack(fill="x", padx=14, pady=2)
                tk.Label(row, text=label, bg=C["card"], fg=C["muted"],
                         font=FONT_SMALL, width=20, anchor="w").pack(side="left")
                tk.Label(row, text=value, bg=C["card"], fg=C["accent3"],
                         font=FONT_MONO, anchor="e").pack(side="right")

        interp = Card(self)
        interp.pack(fill="x", padx=18, pady=12)
        tk.Label(interp, text="📝  Interpretação Automática",
                 bg=C["card"], fg=C["accent"], font=FONT_H2).pack(anchor="w", padx=14, pady=(12, 4))
        for line in interpret_stats(s):
            tk.Label(interp, text=f"  • {line}", bg=C["card"], fg=C["text"],
                     font=FONT_SMALL, anchor="w", justify="left").pack(anchor="w", padx=14, pady=1)
        tk.Label(interp, text="", bg=C["card"]).pack()
