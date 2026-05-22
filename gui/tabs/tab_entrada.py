"""
gui/tabs/tab_entrada.py
=======================
Aba 1 – Entrada de Dados
"""

import tkinter as tk
from tkinter import messagebox, filedialog
import csv

from gui.theme import C, FONT_H2, FONT_H3, FONT_SMALL, FONT_MONO, FONT_BODY
from gui.theme import StyledButton, Card, SectionLabel
from core.stats import parse_numeric, calc_stats, fmt


class TabEntrada(tk.Frame):
    def __init__(self, parent, on_data_ready: callable):
        super().__init__(parent, bg=C["bg"])
        self._on_data_ready = on_data_ready
        self._build()

    def _build(self):
        left = tk.Frame(self, bg=C["bg"], width=460)
        left.pack(side="left", fill="both", padx=18, pady=18)
        left.pack_propagate(False)

        SectionLabel(left, "📋  Entrada de Dados").pack(anchor="w", pady=(0, 10))
        tk.Label(left,
                 text="Digite os valores separados por espaço, vírgula ou ponto-e-vírgula:",
                 bg=C["bg"], fg=C["muted"], font=FONT_SMALL).pack(anchor="w")

        self.txt_input = tk.Text(
            left, height=12, bg=C["card"], fg=C["text"], font=FONT_MONO,
            insertbackground=C["accent"], relief="flat", wrap="word",
            highlightbackground=C["border"], highlightthickness=1,
        )
        self.txt_input.pack(fill="x", pady=8)
        self.txt_input.insert(
            "1.0",
            "12 15 18 21 14 17 19 22 16 13 20 25 11 18 17 15 23 16 19 21",
        )

        br = tk.Frame(left, bg=C["bg"])
        br.pack(fill="x", pady=4)
        StyledButton(br, "✔  Processar Dados", command=self._processar, accent=True).pack(side="left")
        StyledButton(br, "🗑  Limpar",          command=self._limpar,    danger=True).pack(side="left", padx=8)
        StyledButton(br, "📂  Importar CSV",    command=self._importar).pack(side="left")

        self.lbl_count = tk.Label(
            left, text="Nenhum dado processado.",
            bg=C["bg"], fg=C["muted"], font=FONT_SMALL,
        )
        self.lbl_count.pack(anchor="w", pady=6)

        tk.Label(left, text="Dados ordenados:", bg=C["bg"], fg=C["muted"],
                 font=FONT_SMALL).pack(anchor="w")
        self.txt_sorted = tk.Text(
            left, height=4, bg=C["card"], fg=C["accent3"], font=FONT_MONO,
            state="disabled", relief="flat", wrap="word",
            highlightbackground=C["border"], highlightthickness=1,
        )
        self.txt_sorted.pack(fill="x", pady=4)

        right = Card(self)
        right.pack(side="left", fill="both", expand=True, padx=(0, 18), pady=18)

        tk.Label(right, text="ℹ  Como usar", font=FONT_H2,
                 bg=C["card"], fg=C["accent"]).pack(anchor="w", padx=16, pady=(14, 6))

        instructions = [
            ("1. Digite os dados",   "Insira os números separados por espaço, vírgula ou ponto-e-vírgula."),
            ("2. Processe",          "Clique em 'Processar Dados' para calcular todas as estatísticas."),
            ("3. Explore as abas",   "Navegue pelas abas para ver estatísticas, gráficos e tabelas."),
            ("4. Gerador",           "Crie dados aleatórios na aba 'Gerador'."),
            ("5. Importe CSV",       "Importe um .csv com uma coluna de números."),
            ("6. Customização",      "Use as abas de Variáveis, Gráficos e Tabelas para criar dados próprios."),
        ]
        for title, desc in instructions:
            f = tk.Frame(right, bg=C["card"])
            f.pack(fill="x", padx=16, pady=4)
            tk.Label(f, text=title, bg=C["card"], fg=C["accent"], font=FONT_H3).pack(anchor="w")
            tk.Label(f, text=desc,  bg=C["card"], fg=C["text"],   font=FONT_SMALL,
                     wraplength=400, justify="left").pack(anchor="w", padx=8)

    def _processar(self):
        raw  = self.txt_input.get("1.0", "end")
        data = parse_numeric(raw)
        if len(data) < 2:
            messagebox.showwarning("Aviso", "Insira pelo menos 2 valores numéricos.")
            return
        s = calc_stats(data)
        self.lbl_count.config(
            text=(f"✔  {len(data)} valores processados  |  "
                  f"Média={fmt(s['mean'], 2)}  |  DP={fmt(s['std_dev'], 2)}"),
            fg=C["success"],
        )
        sorted_str = "  ".join(fmt(x, 2) for x in sorted(data))
        self.txt_sorted.config(state="normal")
        self.txt_sorted.delete("1.0", "end")
        self.txt_sorted.insert("1.0", sorted_str)
        self.txt_sorted.config(state="disabled")
        self._on_data_ready(data)

    def _limpar(self):
        self.txt_input.delete("1.0", "end")
        self.lbl_count.config(text="Nenhum dado processado.", fg=C["muted"])
        self.txt_sorted.config(state="normal")
        self.txt_sorted.delete("1.0", "end")
        self.txt_sorted.config(state="disabled")
        self._on_data_ready([])

    def _importar(self):
        path = filedialog.askopenfilename(
            filetypes=[("CSV", "*.csv"), ("Texto", "*.txt"), ("Todos", "*.*")]
        )
        if not path:
            return
        try:
            nums = []
            with open(path, newline="", encoding="utf-8-sig") as f:
                for row in csv.reader(f):
                    for cell in row:
                        try:
                            nums.append(float(cell.strip()))
                        except ValueError:
                            pass
            if not nums:
                messagebox.showwarning("Aviso", "Nenhum número encontrado no arquivo.")
                return
            self.txt_input.delete("1.0", "end")
            self.txt_input.insert("1.0", " ".join(str(x) for x in nums))
            self._processar()
        except Exception as e:
            messagebox.showerror("Erro", f"Não foi possível ler o arquivo:\n{e}")

    def load_data(self, data: list):
        """Usado por outras abas para injetar dados na entrada."""
        self.txt_input.delete("1.0", "end")
        self.txt_input.insert("1.0", " ".join(str(x) for x in data))
        self._processar()
