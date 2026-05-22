"""
gui/tabs/tab_sobre.py
=====================
Aba 8 – Sobre o Software
Exibe créditos, informações do autor e dados técnicos do ambiente.
"""

import sys
import platform
import tkinter as tk

from gui.theme import C, FONT_H2, FONT_BODY, FONT_SMALL, Card

AUTHOR = {
    "name":      "Breno Augusto Tamanini",
    "email":     "time.abbeyroad@gmail.com",
    "github":    "github.com/brenoAT",
    "telephone": "(99) 99155-6077",
}

LICENSE  = "MIT License"
YEAR     = "2025"
APP_NAME = "EstatísticaPro"
TAGLINE  = "Ferramenta Educacional de Estatística Básica"


class TabSobre(tk.Frame):
    def __init__(self, parent, version: str = "2.2"):
        super().__init__(parent, bg=C["bg"])
        self._version = version
        self._build()

    def _build(self):
        center = tk.Frame(self, bg=C["bg"])
        center.place(relx=0.5, rely=0.5, anchor="center")

        # ── Ícone + nome ──────────────────────────────────────────────────────
        tk.Label(center, text="∑", font=("Georgia", 62, "bold"),
                 bg=C["bg"], fg=C["accent"]).pack()
        tk.Label(center, text=APP_NAME, font=("Georgia", 26, "bold"),
                 bg=C["bg"], fg=C["text"]).pack()
        tk.Label(center, text=TAGLINE,
                 font=FONT_SMALL, bg=C["bg"], fg=C["muted"]).pack(pady=(2, 0))

        # ── Badge de versão ───────────────────────────────────────────────────
        tk.Label(center, text=f"  Versão {self._version}  ",
                 font=FONT_BODY, bg=C["accent"], fg=C["bg"],
                 padx=10, pady=4).pack(pady=14)

        self._sep(center, 440)

        # ── Card principal ────────────────────────────────────────────────────
        card = Card(center)
        card.pack(pady=14, ipadx=10, ipady=4)

        tk.Label(card, text="Desenvolvido por",
                 font=FONT_SMALL, bg=C["card"], fg=C["muted"]).pack(pady=(16, 2))
        tk.Label(card, text=AUTHOR["name"],
                 font=("Georgia", 17, "bold"), bg=C["card"], fg=C["accent"]).pack()

        self._sep(card, 380)

        contact = tk.Frame(card, bg=C["card"])
        contact.pack(padx=32, pady=4)
        self._info_row(contact, "E-mail",   AUTHOR["email"],     C["accent"])
        self._info_row(contact, "GitHub",   AUTHOR["github"],    C["accent2"])
        self._info_row(contact, "Telefone", AUTHOR["telephone"], C["text"])

        self._sep(card, 380)

        tech = tk.Frame(card, bg=C["card"])
        tech.pack(padx=32, pady=4)
        self._tech_row(tech, "Linguagem", f"Python {sys.version.split()[0]}")
        self._tech_row(tech, "Sistema",   f"{platform.system()} {platform.release()}")
        self._tech_row(tech, "Licença",   LICENSE)
        self._tech_row(tech, "Ano",       YEAR)

        tk.Label(card, text="", bg=C["card"]).pack(pady=4)

        # ── Rodapé ───────────────────────────────────────────────────────────
        self._sep(center, 440)
        tk.Label(center,
                 text=f"Este software é livre e open-source, distribuído sob {LICENSE}.",
                 font=FONT_SMALL, bg=C["bg"], fg=C["muted"]).pack(pady=(10, 2))
        tk.Label(center,
                 text="Criado para apoiar professores de matemática no ensino de estatística básica.",
                 font=FONT_SMALL, bg=C["bg"], fg=C["muted"]).pack()

    def _sep(self, parent, width: int):
        tk.Frame(parent, bg=C["border"], height=1, width=width).pack(pady=12)

    def _info_row(self, parent, label: str, value: str, color: str):
        row = tk.Frame(parent, bg=C["card"])
        row.pack(fill="x", pady=5)
        tk.Label(row, text=label, font=FONT_SMALL, bg=C["card"],
                 fg=C["muted"], width=10, anchor="e").pack(side="left", padx=(0, 12))
        tk.Label(row, text=value, font=FONT_BODY, bg=C["card"],
                 fg=color, anchor="w").pack(side="left")

    def _tech_row(self, parent, label: str, value: str):
        row = tk.Frame(parent, bg=C["card"])
        row.pack(fill="x", pady=3)
        tk.Label(row, text=label, font=FONT_SMALL, bg=C["card"],
                 fg=C["muted"], width=10, anchor="e").pack(side="left", padx=(0, 12))
        tk.Label(row, text=value, font=FONT_SMALL, bg=C["card"],
                 fg=C["text"], anchor="w").pack(side="left")
