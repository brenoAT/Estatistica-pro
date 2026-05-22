"""
gui/tabs/tab_tabelas.py
=======================
Aba 6 – Tabelas Customizadas
Tipos: Tabela Primitiva, ROL, Distribuição de Frequências (sem/com intervalo).
"""

import tkinter as tk
from tkinter import ttk, messagebox

from gui.theme import C, FONT_H2, FONT_H3, FONT_SMALL, FONT_MONO, FONT_BODY
from gui.theme import StyledButton, Card, SectionLabel
from core.stats import parse_numeric, build_freq_table, build_freq_table_intervals, fmt

TABLE_TYPES = [
    "Tabela Primitiva",
    "ROL",
    "Distribuição de Frequências (sem intervalo)",
    "Distribuição de Frequências (com intervalo)",
]


class TabTabelas(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=C["bg"])
        self._build()

    def _build(self):
        left = tk.Frame(self, bg=C["bg"], width=500)
        left.pack(side="left", fill="both", padx=18, pady=18)
        left.pack_propagate(False)

        SectionLabel(left, "📑  Criar Tabela Customizada").pack(anchor="w", pady=(0, 10))

        tk.Label(left, text="Tipo de Tabela:", bg=C["bg"], fg=C["muted"],
                 font=FONT_SMALL).pack(anchor="w")
        self.cmb_type = ttk.Combobox(left, state="readonly", font=FONT_BODY, values=TABLE_TYPES)
        self.cmb_type.set(TABLE_TYPES[0])
        self.cmb_type.pack(fill="x", pady=4)
        self.cmb_type.bind("<<ComboboxSelected>>", self._on_type_change)

        tk.Label(left, text="Título da Tabela:", bg=C["bg"], fg=C["muted"],
                 font=FONT_SMALL).pack(anchor="w", pady=(10, 0))
        self.ent_title = tk.Entry(left, bg=C["card"], fg=C["text"], font=FONT_BODY,
                                   insertbackground=C["accent"], relief="flat",
                                   highlightbackground=C["border"], highlightthickness=1)
        self.ent_title.pack(fill="x", pady=4)
        self.ent_title.insert(0, "Minha Tabela")

        self.lbl_data = tk.Label(left, text="Dados:", bg=C["bg"], fg=C["muted"], font=FONT_SMALL)
        self.lbl_data.pack(anchor="w", pady=(10, 0))
        self.txt_data = tk.Text(
            left, height=6, bg=C["card"], fg=C["text"], font=FONT_MONO,
            insertbackground=C["accent"], relief="flat", wrap="word",
            highlightbackground=C["border"], highlightthickness=1,
        )
        self.txt_data.pack(fill="x", pady=4)
        self.txt_data.insert("1.0", "Valor1,2\nValor2,5\nValor3,3")

        self.extra_frame = tk.Frame(left, bg=C["bg"])
        self.extra_frame.pack(fill="x", pady=4)

        StyledButton(left, "📊 Visualizar", command=self._visualizar,
                     accent=True).pack(pady=10, anchor="w")

        right = Card(self)
        right.pack(side="left", fill="both", expand=True, padx=(0, 18), pady=18)

        tk.Label(right, text="Visualização da Tabela", font=FONT_H2,
                 bg=C["card"], fg=C["accent"]).pack(anchor="w", padx=16, pady=(14, 6))

        self.display = tk.Frame(right, bg=C["card"])
        self.display.pack(fill="both", expand=True, padx=14, pady=10)

        tk.Label(self.display, text="Pressione 'Visualizar' para criar uma tabela.",
                 bg=C["card"], fg=C["muted"], font=FONT_SMALL).pack(pady=20)

        self._on_type_change()

    def _on_type_change(self, event=None):
        for w in self.extra_frame.winfo_children():
            w.destroy()
        tt = self.cmb_type.get()
        if tt == "Tabela Primitiva":
            self.lbl_data.config(text="Dados (Label,Frequência — uma por linha):\nEx: Azul,5")
        else:
            self.lbl_data.config(text="Dados numéricos (separados por espaço ou vírgula):")
        if tt == "Distribuição de Frequências (com intervalo)":
            f = tk.Frame(self.extra_frame, bg=C["bg"])
            f.pack(fill="x", pady=4)
            tk.Label(f, text="Número de intervalos:", bg=C["bg"], fg=C["muted"],
                     font=FONT_SMALL, width=20, anchor="w").pack(side="left")
            self.spn_intervals = tk.Spinbox(f, from_=2, to=20, width=10,
                                             bg=C["card"], fg=C["text"], font=FONT_BODY)
            self.spn_intervals.delete(0, "end")
            self.spn_intervals.insert(0, "5")
            self.spn_intervals.pack(side="left", fill="x", expand=True)

    def _visualizar(self):
        for w in self.display.winfo_children():
            w.destroy()
        tt       = self.cmb_type.get()
        title    = self.ent_title.get()
        data_str = self.txt_data.get("1.0", "end").strip()
        try:
            if tt == "Tabela Primitiva":
                self._render_primitiva(title, data_str)
            elif tt == "ROL":
                self._render_rol(title, data_str)
            elif tt == "Distribuição de Frequências (sem intervalo)":
                self._render_freq(title, data_str)
            elif tt == "Distribuição de Frequências (com intervalo)":
                self._render_freq_interval(title, data_str, int(self.spn_intervals.get()))
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao criar tabela:\n{e}")

    # ── Helpers de renderização ───────────────────────────────────────────────

    def _hrow(self, parent, headers, row=0):
        for col, h in enumerate(headers):
            tk.Label(parent, text=h, bg=C["card"], fg=C["accent3"],
                     font=FONT_H3, relief="raised", padx=12, pady=8).grid(
                row=row, column=col, sticky="nsew")

    def _drow(self, parent, cells, row):
        for col, text in enumerate(cells):
            tk.Label(parent, text=text, bg=C["card"], fg=C["text"],
                     font=FONT_BODY, relief="solid", borderwidth=1,
                     padx=12, pady=6).grid(row=row, column=col, sticky="nsew")

    def _trow(self, parent, cells, row):
        for col, text in enumerate(cells):
            tk.Label(parent, text=text, bg=C["card"], fg=C["accent"],
                     font=FONT_H3, relief="raised", padx=12, pady=8).grid(
                row=row, column=col, sticky="nsew")

    def _title_lbl(self, title):
        tk.Label(self.display, text=title, bg=C["card"], fg=C["accent"],
                 font=FONT_H2).pack(pady=(0, 10))

    def _render_primitiva(self, title, data_str):
        rows = []
        for line in data_str.split("\n"):
            parts = line.split(",")
            if len(parts) == 2:
                rows.append((parts[0].strip(), parts[1].strip()))
        if not rows:
            messagebox.showwarning("Aviso", "Use o formato: Label,Valor (uma por linha).")
            return
        self._title_lbl(title)
        tbl = tk.Frame(self.display, bg=C["border"])
        tbl.pack(fill="x")
        self._hrow(tbl, ["Valor", "Frequência"])
        for i, (v, f) in enumerate(rows, 1):
            self._drow(tbl, [v, f], i)

    def _render_rol(self, title, data_str):
        data = parse_numeric(data_str.replace("\n", " "))
        if not data:
            messagebox.showwarning("Aviso", "Nenhum valor numérico encontrado.")
            return
        data.sort()
        self._title_lbl(title)
        tbl = tk.Frame(self.display, bg=C["border"])
        tbl.pack(fill="x")
        self._hrow(tbl, ["Posição", "Valor"])
        for i, val in enumerate(data, 1):
            self._drow(tbl, [str(i), fmt(val, 2)], i)

    def _render_freq(self, title, data_str):
        data = parse_numeric(data_str.replace("\n", " "))
        if not data:
            messagebox.showwarning("Aviso", "Nenhum valor numérico encontrado.")
            return
        rows  = build_freq_table(data)
        total = sum(r["freq"] for r in rows)
        self._title_lbl(title)
        tbl = tk.Frame(self.display, bg=C["border"])
        tbl.pack(fill="x")
        self._hrow(tbl, ["Valor", "Frequência", "Freq. Relativa (%)", "Freq. Acumulada"])
        for i, r in enumerate(rows, 1):
            self._drow(tbl, [fmt(r["valor"], 1), str(r["freq"]),
                              fmt(r["freq_rel"], 1), str(r["freq_acum"])], i)
        self._trow(tbl, ["Total", str(total), "100.0", str(total)], len(rows) + 1)

    def _render_freq_interval(self, title, data_str, n_intervals):
        data = parse_numeric(data_str.replace("\n", " "))
        if not data:
            messagebox.showwarning("Aviso", "Nenhum valor numérico encontrado.")
            return
        rows  = build_freq_table_intervals(data, n_intervals)
        total = sum(r["freq"] for r in rows)
        self._title_lbl(title)
        tbl = tk.Frame(self.display, bg=C["border"])
        tbl.pack(fill="x")
        self._hrow(tbl, ["Intervalo", "Frequência", "Freq. Relativa (%)",
                          "Freq. Acumulada", "Ponto Médio"])
        for i, r in enumerate(rows, 1):
            self._drow(tbl, [r["intervalo"], str(r["freq"]),
                              fmt(r["freq_rel"], 1), str(r["freq_acum"]),
                              fmt(r["ponto_medio"], 1)], i)
        self._trow(tbl, ["Total", str(total), "100.0", str(total), "-"], len(rows) + 1)
