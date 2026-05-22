"""
gui/theme.py
============
Paleta de cores, fontes e widgets estilizados compartilhados.
Importado por todos os módulos da gui/.
"""

import tkinter as tk
from tkinter import ttk

# ── Paleta ────────────────────────────────────────────────────────────────────
C = {
    "bg":       "#0F1117",
    "panel":    "#1A1D27",
    "card":     "#22263A",
    "accent":   "#4ECDC4",
    "accent2":  "#FF6B6B",
    "accent3":  "#FFE66D",
    "text":     "#E8EAF0",
    "muted":    "#6B7280",
    "border":   "#2D3148",
    "success":  "#56CFB2",
    "warning":  "#F9A825",
    "chart_bg": "#12141E",
}

# ── Fontes ────────────────────────────────────────────────────────────────────
FONT_H1    = ("Georgia",     22, "bold")
FONT_H2    = ("Georgia",     15, "bold")
FONT_H3    = ("Courier New", 12, "bold")
FONT_BODY  = ("Courier New", 11)
FONT_SMALL = ("Courier New",  9)
FONT_MONO  = ("Courier New", 13)
FONT_TAB   = ("Courier New",  9)   # fonte compacta exclusiva das abas


# ── Widgets estilizados ───────────────────────────────────────────────────────

class StyledButton(tk.Button):
    def __init__(self, parent, text, command=None, accent=False, danger=False, **kw):
        color  = C["accent2"] if danger else (C["accent"] if accent else C["border"])
        tcolor = C["bg"] if (accent or danger) else C["text"]
        super().__init__(
            parent, text=text, command=command,
            bg=color, fg=tcolor, relief="flat", cursor="hand2",
            font=FONT_BODY, padx=14, pady=6,
            activebackground=C["accent3"], activeforeground=C["bg"],
            **kw,
        )
        self.bind("<Enter>", lambda e: self.config(bg=C["accent3"], fg=C["bg"]))
        self.bind("<Leave>", lambda e: self.config(bg=color, fg=tcolor))


class Card(tk.Frame):
    def __init__(self, parent, **kw):
        super().__init__(
            parent, bg=C["card"], relief="flat",
            highlightbackground=C["border"], highlightthickness=1, **kw,
        )


class SectionLabel(tk.Label):
    def __init__(self, parent, text, **kw):
        super().__init__(
            parent, text=text, bg=C["panel"], fg=C["accent"], font=FONT_H2, **kw,
        )


def apply_notebook_style():
    """Configura ttk.Notebook com o tema dark e abas compactas."""
    style = ttk.Style()
    style.theme_use("default")
    style.configure("TNotebook",     background=C["bg"],    borderwidth=0)
    style.configure("TNotebook.Tab", background=C["panel"], foreground=C["muted"],
                    font=FONT_TAB, padding=[8, 8])
    style.map("TNotebook.Tab",
              background=[("selected", C["card"])],
              foreground=[("selected", C["accent"])])
