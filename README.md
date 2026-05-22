# ∑ EstatísticaPro

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-informational?style=for-the-badge)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7%2B-11557C?style=for-the-badge&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Version](https://img.shields.io/badge/Versão-2.2-orange?style=for-the-badge)

> **Ferramenta educacional desktop para professores de matemática ensinarem estatística básica de forma visual e interativa.**

---

## 📸 Visão Geral

O **EstatísticaPro** é uma aplicação desktop open-source criada para auxiliar professores de matemática no ensino de estatística descritiva. Com interface gráfica intuitiva e tema escuro moderno, o software cobre desde a entrada de dados até a geração de gráficos e tabelas personalizadas.

---

## ✨ Funcionalidades

| Aba | Descrição |
|-----|-----------|
| 📋 **Entrada de Dados** | Digitação livre, importação de CSV e pré-visualização dos dados ordenados |
| 🔢 **Estatísticas** | Média, mediana, moda, variância, desvio padrão, amplitude, CV e interpretação automática |
| 🎲 **Gerador** | Amostras aleatórias com 6 distribuições (Normal, Uniforme, Binomial, Exponencial, Poisson, Notas) |
| ⚙️ **Variáveis** | Criação de variáveis Quantitativas (Discreta/Contínua) e Qualitativas (Nominal/Ordinal) |
| 🎨 **Gráficos** | Barras, Linhas, Pizza e Dispersão com título e rótulos configuráveis |
| 📑 **Tabelas** | Tabela Primitiva, ROL, Distribuição de Frequências (sem e com intervalo de classes) |
| 📚 **Referência** | Formulário completo com todas as fórmulas e definições de estatística básica |
| ℹ️ **Sobre** | Créditos, informações do autor e dados técnicos do ambiente |

---

## 🛠️ Tecnologias

- **Python 3.10+** — linguagem principal
- **Tkinter** — GUI nativa (já incluída com o Python)
- **Matplotlib 3.7+** — renderização de gráficos
- **NumPy 1.24+** — cálculos numéricos e percentis

---

## 🚀 Como rodar localmente

### Pré-requisitos
- Python 3.10 ou superior → [python.org](https://python.org)

### Passo a passo

```bash
# 1. Clone o repositório
git clone https://github.com/brenoAT/estatistica-pro.git
cd estatistica-pro

# 2. Crie e ative o ambiente virtual
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Execute o programa
python main.py
```

---

## 📦 Gerar executável (.exe) para Windows

> ⚠️ **Execute em um ambiente Windows** para gerar um `.exe` compatível com Windows.

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "EstatisticaPro" main.py
```

O executável será gerado em `dist/EstatisticaPro.exe`.

---

## 🗂️ Estrutura do Projeto

```
estatistica_pro/
├── main.py                      ← Ponto de entrada
├── gui/
│   ├── app.py                   ← Janela principal + composição das abas
│   ├── theme.py                 ← Paleta, fontes e widgets estilizados
│   └── tabs/
│       ├── tab_entrada.py
│       ├── tab_stats.py
│       ├── tab_gerador.py
│       ├── tab_variaveis.py
│       ├── tab_graficos.py
│       ├── tab_tabelas.py
│       ├── tab_referencia.py
│       └── tab_sobre.py
├── core/
│   ├── stats.py                 ← Cálculos estatísticos e tabelas
│   └── data_generator.py        ← Geração de dados aleatórios
├── utils/
│   └── chart_builder.py         ← Renderização de gráficos (Matplotlib)
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 👤 Autor

**Breno Augusto Tamanini**
- GitHub: [@brenoAT](https://github.com/brenoAT)
- E-mail: time.abbeyroad@gmail.com

---

## 📄 Licença

Este projeto está sob a licença **MIT**. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

<p align="center">Feito com ❤️ para professores de matemática</p>
