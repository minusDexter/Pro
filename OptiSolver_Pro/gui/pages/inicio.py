import customtkinter as ctk


class InicioFrame(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        self.grid_columnconfigure(0, weight=1)

        titulo = ctk.CTkLabel(
            self,
            text="OptiSolver Pro",
            font=("Segoe UI", 36, "bold")
        )
        titulo.grid(row=0, column=0, pady=20)

        subtitulo = ctk.CTkLabel(
            self,
            text="Sistema de Optimización No Lineal",
            font=("Segoe UI", 20)
        )
        subtitulo.grid(row=1, column=0, pady=10)

        texto = ctk.CTkTextbox(self, width=800, height=300, font=("Segoe UI", 15))
        texto.grid(row=2, column=0, pady=20)

        texto.insert(
            "1.0",
            "Bienvenido a OptiSolver Pro\n\n"
            "Este sistema permite resolver:\n\n"
            "• Optimización de una variable\n"
            "• Optimización de varias variables\n"
            "• Optimización restringida\n"
            "• Optimización cuadrática\n\n"
            "Seleccione una opción del menú lateral para comenzar."
        )

        texto.configure(state="disabled")