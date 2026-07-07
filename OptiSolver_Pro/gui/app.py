import customtkinter as ctk

from gui.inicio import InicioFrame
from gui.pages.una_variable import UnaVariablePage

class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        # ================= CONFIGURACIÓN =================
        ctk.set_appearance_mode("dark")

        self.title("OptiSolver Pro")
        self.geometry("1400x800")
        self.minsize(1200, 700)

        # ================= GRID PRINCIPAL =================
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(1, weight=1)

        # ================= TOP BAR =================
        self.topbar = ctk.CTkFrame(self, height=60, corner_radius=0)
        self.topbar.grid(row=0, column=0, columnspan=2, sticky="nsew")

        titulo = ctk.CTkLabel(
            self.topbar,
            text="OptiSolver Pro",
            font=("Segoe UI", 24, "bold")
        )
        titulo.pack(side="left", padx=20)

        subtitulo = ctk.CTkLabel(
            self.topbar,
            text="Investigación de Operaciones",
            font=("Segoe UI", 16)
        )
        subtitulo.pack(side="right", padx=20)

        # ================= SIDEBAR =================
        self.sidebar = ctk.CTkFrame(self, width=250, corner_radius=0)
        self.sidebar.grid(row=1, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        self.sidebar.grid_columnconfigure(0, weight=1)

        botones = [
            "INICIO",
            "UNA VARIABLE",
            "VARIAS VARIABLES",
            "RESTRINGIDA",
            "CUADRÁTICA",
        ]

        self.botones = {}

        for i, texto in enumerate(botones):

            btn = ctk.CTkButton(
                self.sidebar,
                text=texto,
                height=45,
                font=("Segoe UI", 14, "bold"),
                command=lambda t=texto: self.cambiar_pagina(t)
            )

            btn.grid(row=i, column=0, padx=10, pady=8, sticky="ew")

            self.botones[texto] = btn

        # ================= CONTENEDOR =================
        self.container = ctk.CTkFrame(self, corner_radius=10)
        self.container.grid(row=1, column=1, sticky="nsew", padx=15, pady=15)

        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.frame_actual = None

        self.mostrar_pagina("INICIO")

        # ================= STATUS BAR =================
        self.status = ctk.CTkLabel(
            self,
            text="Estado: Listo",
            anchor="w"
        )
        self.status.grid(row=2, column=0, columnspan=2, sticky="ew")

    # =====================================================

    def cambiar_pagina(self, pagina):

        self.mostrar_pagina(pagina)
        self.status.configure(text=f"Estado: {pagina}")

    # =====================================================

    def mostrar_pagina(self, pagina):

        if self.frame_actual:
            self.frame_actual.destroy()

        if pagina == "INICIO":
            from gui.inicio import InicioFrame
            self.frame_actual = InicioFrame(self.container)
        elif pagina == "UNA VARIABLE":
            from gui.pages.una_variable import UnaVariablePage
            self.frame_actual = UnaVariablePage(self.container)
        elif pagina == "VARIAS VARIABLES":
            from gui.pages.varias_variables import VariasVariablesPage
            self.frame_actual = VariasVariablesPage(self.container)
        elif pagina == "RESTRINGIDA":
            from gui.pages.restringida import RestringidaPage
            self.frame_actual = RestringidaPage(self.container)
        elif pagina == "CUADRÁTICA":
            from gui.pages.cuadratica import CuadraticaPage
            self.frame_actual = CuadraticaPage(self.container)  
        else:
            self.frame_actual = ctk.CTkFrame(self.container)

            ctk.CTkLabel(
                self.frame_actual,
                text=f"Sección: {pagina}",
                font=("Segoe UI", 30, "bold")
            ).pack(expand=True)

        self.frame_actual.grid(row=0, column=0, sticky="nsew")