"""
gui/tabs/tab_gerador.py
=======================
Aba 3 – Gerador de Dados Aleatórios
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv

from gui.theme import C, FONT_H3, FONT_SMALL, FONT_MONO, FONT_BODY
from gui.theme import StyledButton, SectionLabel
from core.stats import calc_stats, fmt
from core.data_generator import generate, DISTRIBUTIONS


class TabGerador(tk.Frame):
    def __init__(self, parent, on_copy_to_entrada: callable):
        super().__init__(parent, bg=C["bg"])
        self._on_copy = on_copy_to_entrada
        self._gen_data: list = []
        self._gen_fields: dict = {}
        self._build()

    def _build(self):
        left = tk.Frame(self, bg=C["bg"], width=380)
        left.pack(side="left", fill="both", padx=18, pady=18)
        left.pack_propagate(False)

        SectionLabel(left, "🎲  Gerador de Dados Aleatórios").pack(anchor="w", pady=(0, 10))

        tk.Label(left, text="Distribuição:", bg=C["bg"], fg=C["muted"],
                 font=FONT_SMALL).pack(anchor="w")
        self.cmb_dist = ttk.Combobox(left, state="readonly", font=FONT_BODY,
                                      values=list(DISTRIBUTIONS.keys()))
        self.cmb_dist.set("Normal")
        self.cmb_dist.pack(fill="x", pady=4)
        self.cmb_dist.bind("<<ComboboxSelected>>", self._update_params)

        self.params_frame = tk.Frame(left, bg=C["bg"])
        self.params_frame.pack(fill="x", pady=4)

        tk.Label(left, text="Quantidade de valores:", bg=C["bg"], fg=C["muted"],
                 font=FONT_SMALL).pack(anchor="w", pady=(8, 0))
        self.scale_n = tk.Scale(left, from_=5, to=200, orient="horizontal",
                                bg=C["bg"], fg=C["text"], troughcolor=C["card"],
                                highlightthickness=0, font=FONT_SMALL)
        self.scale_n.set(30)
        self.scale_n.pack(fill="x")

        self.var_seed = tk.BooleanVar(value=False)
        tk.Checkbutton(left, text="Usar semente fixa (reprodutível)",
                       variable=self.var_seed, bg=C["bg"], fg=C["text"],
                       selectcolor=C["card"], activebackground=C["bg"],
                       font=FONT_SMALL).pack(anchor="w", pady=4)

        StyledButton(left, "🎲  Gerar Dados", command=self._gerar,
                     accent=True).pack(pady=10, fill="x")

        right = tk.Frame(self, bg=C["bg"])
        right.pack(side="left", fill="both", expand=True, padx=(0, 18), pady=18)

        tk.Label(right, text="Dados gerados:", bg=C["bg"], fg=C["muted"],
                 font=FONT_SMALL).pack(anchor="w")
        self.txt_output = tk.Text(
            right, height=10, bg=C["card"], fg=C["accent3"], font=FONT_MONO,
            state="disabled", relief="flat", wrap="word",
            highlightbackground=C["border"], highlightthickness=1,
        )
        self.txt_output.pack(fill="x", pady=4)

        btn_row = tk.Frame(right, bg=C["bg"])
        btn_row.pack(fill="x", pady=4)
        StyledButton(btn_row, "📋  Copiar para Entrada",
                     command=self._copiar).pack(side="left")
        StyledButton(btn_row, "💾  Exportar CSV",
                     command=self._exportar).pack(side="left", padx=8)

        self.lbl_stats = tk.Label(right, text="", bg=C["bg"], fg=C["muted"],
                                   font=FONT_SMALL, justify="left")
        self.lbl_stats.pack(anchor="w", pady=6)

        self._update_params()

    def _update_params(self, event=None):
        for w in self.params_frame.winfo_children():
            w.destroy()
        self._gen_fields = {}
        dist = self.cmb_dist.get()
        for key, label, default in DISTRIBUTIONS.get(dist, []):
            f = tk.Frame(self.params_frame, bg=C["bg"])
            f.pack(fill="x", pady=2)
            tk.Label(f, text=label, bg=C["bg"], fg=C["muted"],
                     font=FONT_SMALL, width=16, anchor="w").pack(side="left")
            var = tk.StringVar(value=default)
            tk.Entry(f, textvariable=var, bg=C["card"], fg=C["text"],
                     font=FONT_BODY, insertbackground=C["accent"], relief="flat",
                     highlightbackground=C["border"],
                     highlightthickness=1).pack(side="left", fill="x", expand=True)
            self._gen_fields[key] = var

    def _gerar(self):
        dist   = self.cmb_dist.get()
        n      = int(self.scale_n.get())
        params = {k: v.get() for k, v in self._gen_fields.items()}
        try:
            data = generate(dist, n, params, seed=self.var_seed.get())
        except Exception as e:
            messagebox.showerror("Erro", f"Parâmetros inválidos:\n{e}")
            return

        self._gen_data = data
        self.txt_output.config(state="normal")
        self.txt_output.delete("1.0", "end")
        self.txt_output.insert("1.0", " ".join(str(x) for x in data))
        self.txt_output.config(state="disabled")

        s = calc_stats(data)
        self.lbl_stats.config(
            text=(f"n={s['n']}  Média={fmt(s['mean'], 2)}  Mediana={fmt(s['median'], 2)}  "
                  f"Desvio={fmt(s['std_dev'], 2)}  Min={fmt(s['min'], 2)}  Max={fmt(s['max'], 2)}")
        )

    def _copiar(self):
        if not self._gen_data:
            messagebox.showwarning("Aviso", "Gere os dados primeiro.")
            return
        self._on_copy(self._gen_data)
        messagebox.showinfo("✔", "Dados copiados e processados!")

    def _exportar(self):
        if not self._gen_data:
            messagebox.showwarning("Aviso", "Gere os dados primeiro.")
            return
        path = filedialog.asksaveasfilename(defaultextension=".csv",
                                             filetypes=[("CSV", "*.csv")])
        if path:
            with open(path, "w", newline="") as f:
                w = csv.writer(f)
                w.writerow(["valor"])
                for v in self._gen_data:
                    w.writerow([v])
            messagebox.showinfo("✔", f"Exportado para:\n{path}")
