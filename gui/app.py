"""
gui/app.py
==========
Janela principal da aplicação.
Instancia o ttk.Notebook e compõe todas as abas.
"""

import tkinter as tk
from tkinter import ttk

from gui.theme import C, FONT_H1, FONT_SMALL, apply_notebook_style
from gui.tabs.tab_entrada    import TabEntrada
from gui.tabs.tab_stats      import TabStats
from gui.tabs.tab_gerador    import TabGerador
from gui.tabs.tab_variaveis  import TabVariaveis
from gui.tabs.tab_graficos   import TabGraficos
from gui.tabs.tab_tabelas    import TabTabelas
from gui.tabs.tab_referencia import TabReferencia
from gui.tabs.tab_sobre      import TabSobre

APP_VERSION = "2.2"


class EstatisticaApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("EstatísticaPro  ·  Ensino de Estatística Básica")
        self.geometry("1400x850")
        self.minsize(1100, 700)
        self.configure(bg=C["bg"])
        self._build_header()
        self._build_notebook()

    def _build_header(self):
        header = tk.Frame(self, bg=C["panel"], height=56)
        header.pack(fill="x", side="top")
        header.pack_propagate(False)

        tk.Label(header, text="∑ EstatísticaPro", font=FONT_H1,
                 bg=C["panel"], fg=C["accent"]).pack(side="left", padx=24, pady=10)
        tk.Label(header,
                 text="Ferramenta Educacional para Professores de Matemática",
                 font=FONT_SMALL, bg=C["panel"], fg=C["muted"]).pack(side="left", pady=10)
        tk.Label(header, text=f" v{APP_VERSION} ", font=FONT_SMALL,
                 bg=C["accent"], fg=C["bg"]).pack(side="right", padx=20, pady=16)

    def _build_notebook(self):
        apply_notebook_style()
        nb = ttk.Notebook(self)
        nb.pack(fill="both", expand=True)

        self.tab_stats      = TabStats(nb)
        self.tab_entrada    = TabEntrada(nb, on_data_ready=self._on_data_ready)
        self.tab_gerador    = TabGerador(nb, on_copy_to_entrada=self._load_data_into_entrada)
        self.tab_variaveis  = TabVariaveis(nb, on_copy_to_entrada=self._load_data_into_entrada)
        self.tab_graficos   = TabGraficos(nb)
        self.tab_tabelas    = TabTabelas(nb)
        self.tab_referencia = TabReferencia(nb)
        self.tab_sobre      = TabSobre(nb, version=APP_VERSION)

        nb.add(self.tab_entrada,    text="📋 Entrada")
        nb.add(self.tab_stats,      text="🔢 Estatísticas")
        nb.add(self.tab_gerador,    text="🎲 Gerador")
        nb.add(self.tab_variaveis,  text="⚙️ Variáveis")
        nb.add(self.tab_graficos,   text="🎨 Gráficos")
        nb.add(self.tab_tabelas,    text="📑 Tabelas")
        nb.add(self.tab_referencia, text="📚 Referência")
        nb.add(self.tab_sobre,      text="ℹ️ Sobre")

    def _on_data_ready(self, data: list):
        self.tab_stats.update(data)

    def _load_data_into_entrada(self, data: list):
        self.tab_entrada.load_data(data)
