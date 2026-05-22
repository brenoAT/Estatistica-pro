"""
EstatísticaPro v2.2
===================
Ponto de entrada da aplicação. Não contém lógica de negócio.
"""

from gui.app import EstatisticaApp


def main():
    app = EstatisticaApp()
    app.mainloop()


if __name__ == "__main__":
    main()
