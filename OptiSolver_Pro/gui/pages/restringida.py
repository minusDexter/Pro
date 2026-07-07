import customtkinter as ctk
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class RestringidaPage(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        self.grid_columnconfigure(0, weight=1)

        # ================= TITULO =================
        titulo = ctk.CTkLabel(
            self,
            text="Optimización Restringida (Lagrange Multivariable)",
            font=("Segoe UI", 24, "bold")
        )
        titulo.grid(row=0, column=0, pady=10)

        # ================= FUNCION =================
        self.f_entry = ctk.CTkEntry(
            self,
            width=500,
            placeholder_text="f(x,y,z) ej: x**2 + y**2"
        )
        self.f_entry.grid(row=1, column=0, pady=5)

        # ================= RESTRICCION =================
        self.g_entry = ctk.CTkEntry(
            self,
            width=500,
            placeholder_text="g(x,y,z)=0 ej: x + y - 1"
        )
        self.g_entry.grid(row=2, column=0, pady=5)

        # ================= BOTON =================
        boton = ctk.CTkButton(
            self,
            text="Resolver Lagrange",
            command=self.resolver
        )
        boton.grid(row=3, column=0, pady=10)

        # ================= SALIDA =================
        self.salida = ctk.CTkTextbox(self, width=850, height=500)
        self.salida.grid(row=4, column=0, pady=10)

    # ==================================================

    def resolver(self):

        self.salida.delete("0.0", "end")

        try:

            funcion = self.f_entry.get().strip()
            restriccion = self.g_entry.get().strip()

            if funcion == "":

                self.salida.insert(
                    "end",
                    "=========================================\n"
                    "ERROR DE VALIDACIÓN\n"
                    "=========================================\n\n"
                    "Debe ingresar la función objetivo.\n"
                )

                return

            if restriccion == "":

                self.salida.insert(
                    "end",
                    "=========================================\n"
                    "ERROR DE VALIDACIÓN\n"
                    "=========================================\n\n"
                    "Debe ingresar la restricción.\n"
                )

                return

            f = sp.sympify(funcion)
            g = sp.sympify(restriccion)

            if not self.validar_funciones(f, g):
                return
            
            f = sp.sympify(self.f_entry.get())
            g = sp.sympify(self.g_entry.get())

            vars = sorted(list(f.free_symbols), key=lambda s: s.name)

            if len(vars) > 3:
                self.salida.insert("end", "Máximo 3 variables\n")
                return

            self.salida.insert("end", "==============================\n")
            self.salida.insert("end", "FUNCIÓN OBJETIVO\n")
            self.salida.insert("end", f"f = {f}\n\n")

            self.salida.insert("end", "RESTRICCIÓN\n")
            self.salida.insert("end", f"g = {g} = 0\n\n")

            # ==================================================
            # 1 VARIABLE (CASO RARO)
            # ==================================================
            if len(vars) == 1:

                x = vars[0]
                l = sp.Symbol('l')

                L = f + l * g

                self.salida.insert("end", "LAGRANGIANO\n")
                self.salida.insert("end", f"L = {L}\n\n")

                Lx = sp.diff(L, x)
                Ll = sp.diff(L, l)

                self.salida.insert("end", "SISTEMA\n")
                self.salida.insert("end", f"{Lx} = 0\n{Ll} = 0\n\n")

                sol = sp.solve([Lx, Ll], (x, l), dict=True)

            # ==================================================
            # 2 VARIABLES
            # ==================================================
            elif len(vars) == 2:

                x, y = vars
                l = sp.Symbol('l')

                L = f + l * g

                self.salida.insert("end", "LAGRANGIANO\n")
                self.salida.insert("end", f"L = {L}\n\n")

                Lx = sp.diff(L, x)
                Ly = sp.diff(L, y)
                Ll = sp.diff(L, l)

                self.salida.insert("end", "SISTEMA\n")
                self.salida.insert("end", f"{Lx} = 0\n")
                self.salida.insert("end", f"{Ly} = 0\n")
                self.salida.insert("end", f"{Ll} = 0\n\n")

                sol = sp.solve([Lx, Ly, Ll], (x, y, l), dict=True)

            # ==================================================
            # 3 VARIABLES
            # ==================================================
            else:

                x, y, z = vars
                l = sp.Symbol('l')

                L = f + l * g

                self.salida.insert("end", "LAGRANGIANO\n")
                self.salida.insert("end", f"L = {L}\n\n")

                Lx = sp.diff(L, x)
                Ly = sp.diff(L, y)
                Lz = sp.diff(L, z)
                Ll = sp.diff(L, l)

                self.salida.insert("end", "SISTEMA\n")
                self.salida.insert("end", f"{Lx} = 0\n")
                self.salida.insert("end", f"{Ly} = 0\n")
                self.salida.insert("end", f"{Lz} = 0\n")
                self.salida.insert("end", f"{Ll} = 0\n\n")

                sol = sp.solve([Lx, Ly, Lz, Ll], (x, y, z, l), dict=True)

            # ==================================================
            # RESULTADOS
            # ==================================================

            if not sol:
                self.salida.insert("end", "No hay solución\n")
                return

            puntos = []

            self.salida.insert("end", "SOLUCIÓN\n\n")

            for i, s in enumerate(sol):

                self.salida.insert("end", f"Solución {i+1}\n")

                for v in vars:
                    self.salida.insert("end", f"{v} = {s[v]}\n")

                self.salida.insert("end", f"λ = {s[l]}\n\n")

                puntos.append(tuple(s[v] for v in vars))

                # VERIFICACIÓN
                self.salida.insert("end", "VERIFICACIÓN\n")

                for eq in ([Lx, Ly] if len(vars) == 2 else [Lx, Ly, Lz] if len(vars) == 3 else [Lx]):
                    self.salida.insert("end", f"{eq} = {eq.subs(s)}\n")

                self.salida.insert("end", f"{Ll} = {Ll.subs(s)}\n\n")

            # ==================================================
            # GRÁFICA (solo 2D y 3D útiles)
            # ==================================================

            self.graficar(f, g, vars, sol, puntos)

        except Exception as e:
            self.salida.insert("end", f"Error: {str(e)}")


    # ==================================================
    # VALIDACIÓN
    # ==================================================

    def validar_funciones(self, f, g):

        variables = f.free_symbols.union(g.free_symbols)

        # -------- función sin variables --------

        if len(f.free_symbols) == 0:

            self.salida.insert(
                "end",
                "=========================================\n"
                "ERROR DE VALIDACIÓN\n"
                "=========================================\n\n"
                "La función objetivo no contiene variables.\n"
            )

            return False

        # -------- restricción sin variables --------

        if len(g.free_symbols) == 0:

            self.salida.insert(
                "end",
                "=========================================\n"
                "ERROR DE VALIDACIÓN\n"
                "=========================================\n\n"
                "La restricción no contiene variables.\n"
            )

            return False

        # -------- máximo 3 variables --------

        if len(variables) > 3:

            self.salida.insert(
                "end",
                "=========================================\n"
                "ERROR DE VALIDACIÓN\n"
                "=========================================\n\n"
                "Solo se permiten problemas\n"
                "de hasta tres variables.\n"
            )

            return False

        # -------- variables permitidas --------

        permitidas = {"x", "y", "z"}

        for v in variables:

            if str(v) not in permitidas:

                self.salida.insert(
                    "end",
                    "=========================================\n"
                    "ERROR DE VALIDACIÓN\n"
                    "=========================================\n\n"
                    f"Variable no permitida: {v}\n\n"
                    "Solo se aceptan:\n"
                    "x\n"
                    "y\n"
                    "z\n"
                )

                return False

        # -------- mismas variables --------

        if f.free_symbols != g.free_symbols:

            self.salida.insert(
                "end",
                "=========================================\n"
                "ERROR DE VALIDACIÓN\n"
                "=========================================\n\n"
                "La función objetivo y la restricción\n"
                "deben usar las mismas variables.\n\n"
                f"Función: {sorted([str(v) for v in f.free_symbols])}\n"
                f"Restricción: {sorted([str(v) for v in g.free_symbols])}\n"
            )

            return False

        return True
    # ==================================================
    # GRÁFICA
    # ==================================================

    def graficar(self, f, g, vars, sol, puntos):

        win = ctk.CTkToplevel(self)
        win.title("Gráfica Lagrange")
        win.geometry("750x550")

        fig = plt.Figure()

        # ================= 1 VARIABLE =================
        if len(vars) == 1:

            x = vars[0]
            f_np = sp.lambdify(x, f, "numpy")

            X = np.linspace(-10, 10, 400)
            Y = f_np(X)

            ax = fig.add_subplot(111)
            ax.plot(X, Y)

            for p in puntos:
                ax.plot(float(p[0]), f_np(float(p[0])), 'ro')

            ax.set_title("Lagrange 1D")

        # ================= 2 VARIABLES =================
        elif len(vars) == 2:

            x, y = vars
            f_np = sp.lambdify((x, y), f, "numpy")
            g_np = sp.lambdify((x, y), g, "numpy")

            X = np.linspace(-5, 5, 200)
            Y = np.linspace(-5, 5, 200)
            X, Y = np.meshgrid(X, Y)

            Z = f_np(X, Y)
            G = g_np(X, Y)

            ax = fig.add_subplot(111)

            cont = ax.contour(X, Y, Z, levels=20)
            ax.clabel(cont)

            ax.contour(X, Y, G, levels=[0], colors='blue')

            for p in puntos:
                ax.plot(float(p[0]), float(p[1]), 'ro')

            ax.set_title("Lagrange 2D")

        # ================= 3 VARIABLES =================
        else:

            x, y, z = vars
            f_np = sp.lambdify((x, y, z), f, "numpy")

            X = np.linspace(-3, 3, 30)
            Y = np.linspace(-3, 3, 30)
            X, Y = np.meshgrid(X, Y)

            Z = f_np(X, Y, 0)

            ax = fig.add_subplot(111, projection='3d')

            ax.plot_surface(X, Y, Z, alpha=0.7)

            for p in puntos:
                ax.scatter(float(p[0]), float(p[1]), float(p[2]), color='red')

            ax.set_title("Lagrange 3D")

        canvas = FigureCanvasTkAgg(fig, master=win)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)