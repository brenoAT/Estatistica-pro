"""
gui/tabs/tab_variaveis.py
=========================
Aba 4 – Variáveis Customizadas
"""

import tkinter as tk
from tkinter import ttk, messagebox

from gui.theme import C, FONT_H2, FONT_H3, FONT_SMALL, FONT_MONO, FONT_BODY
from gui.theme import StyledButton, Card, SectionLabel
from core.stats import parse_categorical, fmt

VAR_TYPES = [
    "Quantitativa Discreta",
    "Quantitativa Contínua",
    "Qualitativa Nominal",
    "Qualitativa Ordinal",
]


class TabVariaveis(tk.Frame):
    def __init__(self, parent, on_copy_to_entrada: callable):
        super().__init__(parent, bg=C["bg"])
        self._on_copy = on_copy_to_entrada
        self._vars: dict = {}
        self._build()

    def _build(self):
        left = tk.Frame(self, bg=C["bg"], width=500)
        left.pack(side="left", fill="both", padx=18, pady=18)
        left.pack_propagate(False)

        SectionLabel(left, "⚙️  Criar Variável Customizada").pack(anchor="w", pady=(0, 10))

        tk.Label(left, text="Tipo de Variável:", bg=C["bg"], fg=C["muted"],
                 font=FONT_SMALL).pack(anchor="w")
        self.cmb_type = ttk.Combobox(left, state="readonly", font=FONT_BODY, values=VAR_TYPES)
        self.cmb_type.set(VAR_TYPES[0])
        self.cmb_type.pack(fill="x", pady=4)
        self.cmb_type.bind("<<ComboboxSelected>>", self._on_type_change)

        tk.Label(left, text="Nome da variável:", bg=C["bg"], fg=C["muted"],
                 font=FONT_SMALL).pack(anchor="w", pady=(10, 0))
        self.ent_name = tk.Entry(left, bg=C["card"], fg=C["text"], font=FONT_BODY,
                                  insertbackground=C["accent"], relief="flat",
                                  highlightbackground=C["border"], highlightthickness=1)
        self.ent_name.pack(fill="x", pady=4)

        self.lbl_input = tk.Label(left, text="Valor (apenas um):",
                                   bg=C["bg"], fg=C["muted"], font=FONT_SMALL)
        self.lbl_input.pack(anchor="w", pady=(10, 0))

        self.ent_value = tk.Entry(left, bg=C["card"], fg=C["text"], font=FONT_BODY,
                                   insertbackground=C["accent"], relief="flat",
                                   highlightbackground=C["border"], highlightthickness=1)
        self.ent_value.pack(fill="x", pady=4)

        self.txt_categories = tk.Text(
            left, height=4, bg=C["card"], fg=C["text"], font=FONT_MONO,
            insertbackground=C["accent"], relief="flat", wrap="word",
            highlightbackground=C["border"], highlightthickness=1,
        )

        tk.Label(left, text="Descrição (opcional):", bg=C["bg"], fg=C["muted"],
                 font=FONT_SMALL).pack(anchor="w", pady=(10, 0))
        self.txt_desc = tk.Text(
            left, height=2, bg=C["card"], fg=C["text"], font=FONT_SMALL,
            insertbackground=C["accent"], relief="flat", wrap="word",
            highlightbackground=C["border"], highlightthickness=1,
        )
        self.txt_desc.pack(fill="x", pady=4)

        btn_frame = tk.Frame(left, bg=C["bg"])
        btn_frame.pack(fill="x", pady=10)
        StyledButton(btn_frame, "➕ Adicionar", command=self._add, accent=True).pack(side="left", padx=4)
        StyledButton(btn_frame, "🗑  Limpar",   command=self._clear).pack(side="left", padx=4)

        right = Card(self)
        right.pack(side="left", fill="both", expand=True, padx=(0, 18), pady=18)

        tk.Label(right, text="📊  Variáveis Criadas", font=FONT_H2,
                 bg=C["card"], fg=C["accent"]).pack(anchor="w", padx=16, pady=(14, 6))

        self.list_frame = tk.Frame(right, bg=C["card"])
        self.list_frame.pack(fill="both", expand=True, padx=14, pady=10)

        self._render_list()
        self._on_type_change()

    def _on_type_change(self, event=None):
        vt = self.cmb_type.get()
        if self.txt_categories.winfo_manager():
            self.txt_categories.pack_forget()
        if self.ent_value.winfo_manager():
            self.ent_value.pack_forget()
        if vt.startswith("Quantitativa"):
            self.lbl_input.config(text="Valor (apenas um):")
            self.ent_value.pack(fill="x", pady=4)
        else:
            self.lbl_input.config(text="Categorias (uma por linha ou separadas por vírgula):")
            self.txt_categories.pack(fill="x", pady=4)

    def _clear(self):
        self.ent_name.delete(0, "end")
        self.ent_value.delete(0, "end")
        self.txt_categories.delete("1.0", "end")
        self.txt_desc.delete("1.0", "end")

    def _add(self):
        vt   = self.cmb_type.get()
        name = self.ent_name.get().strip()
        desc = self.txt_desc.get("1.0", "end").strip()

        if not name:
            messagebox.showwarning("Aviso", "Digite um nome para a variável.")
            return

        if vt.startswith("Quantitativa"):
            try:
                value = float(self.ent_value.get().strip())
            except ValueError:
                messagebox.showwarning("Aviso", "Digite um valor numérico válido.")
                return
            self._vars[name] = {"type": vt, "value": value, "description": desc}
        else:
            cats = parse_categorical(self.txt_categories.get("1.0", "end").strip())
            if not cats:
                messagebox.showwarning("Aviso", "Digite pelo menos uma categoria.")
                return
            self._vars[name] = {"type": vt, "categories": cats, "description": desc}

        self._clear()
        self._render_list()
        messagebox.showinfo("✔", f"Variável '{name}' adicionada!")

    def _delete(self, name: str):
        if messagebox.askyesno("Confirmar", f"Deletar variável '{name}'?"):
            del self._vars[name]
            self._render_list()

    def _render_list(self):
        for w in self.list_frame.winfo_children():
            w.destroy()

        if not self._vars:
            tk.Label(self.list_frame, text="Nenhuma variável criada ainda.",
                     bg=C["card"], fg=C["muted"], font=FONT_SMALL).pack(pady=20)
            return

        for name, info in self._vars.items():
            outer = tk.Frame(self.list_frame, bg=C["border"])
            outer.pack(fill="x", pady=6)
            inner = tk.Frame(outer, bg=C["card"])
            inner.pack(fill="x", padx=1, pady=1)

            tk.Label(inner, text=f"📌  {name}", bg=C["card"], fg=C["accent3"],
                     font=FONT_H3).pack(anchor="w", padx=12, pady=(8, 2))
            tk.Label(inner, text=f"Tipo: {info['type']}", bg=C["card"], fg=C["muted"],
                     font=FONT_SMALL).pack(anchor="w", padx=12)

            if info["type"].startswith("Quantitativa"):
                tk.Label(inner, text=f"Valor: {fmt(info['value'], 2)}", bg=C["card"],
                         fg=C["accent"], font=FONT_SMALL).pack(anchor="w", padx=12)
            else:
                cats    = info.get("categories", [])
                preview = " | ".join(cats[:10]) + ("..." if len(cats) > 10 else "")
                tk.Label(inner, text=f"Categorias: {preview}", bg=C["card"], fg=C["accent"],
                         font=FONT_SMALL, wraplength=350).pack(anchor="w", padx=12)

            if info.get("description"):
                tk.Label(inner, text=info["description"], bg=C["card"], fg=C["text"],
                         font=FONT_SMALL, wraplength=300, justify="left").pack(anchor="w", padx=12)

            bf = tk.Frame(inner, bg=C["card"])
            bf.pack(anchor="e", padx=12, pady=(4, 8))

            if info["type"].startswith("Quantitativa"):
                StyledButton(bf, "📋 Copiar",
                             command=lambda n=name: self._copy_quant(n)).pack(side="left", padx=4)
            else:
                StyledButton(bf, "📋 Ver Lista",
                             command=lambda n=name: self._view_qual(n)).pack(side="left", padx=4)

            StyledButton(bf, "🗑", command=lambda n=name: self._delete(n),
                         danger=True).pack(side="left", padx=2)

    def _copy_quant(self, name: str):
        self._on_copy([self._vars[name]["value"]])
        messagebox.showinfo("✔", f"Variável '{name}' copiada para a entrada!")

    def _view_qual(self, name: str):
        cats = self._vars[name].get("categories", [])
        messagebox.showinfo(f"Variável: {name}",
                            f"Categorias ({len(cats)}):\n\n" + "\n".join(cats))
