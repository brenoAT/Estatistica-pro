"""
gui/tabs/tab_graficos.py
========================
Aba 5 – Gráficos Customizados
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk

from gui.theme import C, FONT_SMALL, FONT_MONO, FONT_BODY
from gui.theme import StyledButton, SectionLabel
from utils.chart_builder import plot_custom, CHART_BG

GRAPH_TYPES = ["Barras Simples", "Linhas", "Pizza", "Dispersão"]


class TabGraficos(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=C["bg"])
        self._current = None
        self._build()

    def _build(self):
        left = tk.Frame(self, bg=C["bg"], width=480)
        left.pack(side="left", fill="both", padx=18, pady=18)
        left.pack_propagate(False)

        SectionLabel(left, "🎨  Criar Gráfico Customizado").pack(anchor="w", pady=(0, 10))

        def labeled_entry(label, default=""):
            tk.Label(left, text=label, bg=C["bg"], fg=C["muted"],
                     font=FONT_SMALL).pack(anchor="w", pady=(10, 0))
            ent = tk.Entry(left, bg=C["card"], fg=C["text"], font=FONT_BODY,
                           insertbackground=C["accent"], relief="flat",
                           highlightbackground=C["border"], highlightthickness=1)
            ent.pack(fill="x", pady=4)
            ent.insert(0, default)
            return ent

        tk.Label(left, text="Tipo de Gráfico:", bg=C["bg"], fg=C["muted"],
                 font=FONT_SMALL).pack(anchor="w")
        self.cmb_type = ttk.Combobox(left, state="readonly", font=FONT_BODY, values=GRAPH_TYPES)
        self.cmb_type.set(GRAPH_TYPES[0])
        self.cmb_type.pack(fill="x", pady=4)

        self.ent_title  = labeled_entry("Título do Gráfico:", "Meu Gráfico")
        self.ent_xlabel = labeled_entry("Rótulo X:", "Categorias")
        self.ent_ylabel = labeled_entry("Rótulo Y:", "Valores")

        tk.Label(left,
                 text="Dados (separados por |):\nEx: Cat1,5 | Cat2,10 | Cat3,8",
                 bg=C["bg"], fg=C["muted"], font=FONT_SMALL).pack(anchor="w", pady=(10, 0))
        self.txt_data = tk.Text(
            left, height=4, bg=C["card"], fg=C["text"], font=FONT_MONO,
            insertbackground=C["accent"], relief="flat", wrap="word",
            highlightbackground=C["border"], highlightthickness=1,
        )
        self.txt_data.pack(fill="x", pady=4)
        self.txt_data.insert("1.0", "Item A,15 | Item B,22 | Item C,18 | Item D,25")

        btn_frame = tk.Frame(left, bg=C["bg"])
        btn_frame.pack(fill="x", pady=10)
        StyledButton(btn_frame, "📊 Visualizar", command=self._visualizar,
                     accent=True).pack(side="left", padx=4)
        StyledButton(btn_frame, "💾 Salvar", command=self._salvar).pack(side="left", padx=4)

        right = tk.Frame(self, bg=CHART_BG)
        right.pack(side="left", fill="both", expand=True, padx=(0, 18), pady=18)

        self.fig    = Figure(figsize=(8, 5), dpi=100, facecolor=CHART_BG)
        self.canvas = FigureCanvasTkAgg(self.fig, master=right)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

        tb_frame = tk.Frame(right, bg=CHART_BG)
        tb_frame.pack(fill="x")
        NavigationToolbar2Tk(self.canvas, tb_frame)

        self._placeholder()

    def _placeholder(self):
        self.fig.clear()
        ax = self.fig.add_subplot(111, facecolor=CHART_BG)
        ax.text(0.5, 0.5, 'Pressione "Visualizar" para criar um gráfico',
                ha="center", va="center", transform=ax.transAxes,
                color=C["muted"], fontsize=12)
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.set_xticks([])
        ax.set_yticks([])
        self.canvas.draw()

    def _parse_input(self):
        raw = self.txt_data.get("1.0", "end").strip()
        labels, values = [], []
        for pair in raw.split("|"):
            parts = pair.strip().split(",")
            if len(parts) == 2:
                labels.append(parts[0].strip())
                try:
                    values.append(float(parts[1].strip()))
                except ValueError:
                    pass
        return labels, values

    def _visualizar(self):
        labels, values = self._parse_input()
        if not labels or not values:
            messagebox.showwarning("Erro", "Formato inválido.\nUse: Label,Valor | Label,Valor")
            return
        try:
            plot_custom(
                self.fig,
                graph_type=self.cmb_type.get(),
                labels=labels,
                values=values,
                title=self.ent_title.get(),
                xlabel=self.ent_xlabel.get(),
                ylabel=self.ent_ylabel.get(),
            )
            self.canvas.draw()
            self._current = True
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao criar gráfico:\n{e}")

    def _salvar(self):
        if not self._current:
            messagebox.showwarning("Aviso", "Crie um gráfico primeiro.")
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG", "*.png"), ("PDF", "*.pdf")],
        )
        if path:
            self.fig.savefig(path, facecolor=CHART_BG, edgecolor="none")
            messagebox.showinfo("✔", f"Gráfico salvo em:\n{path}")
