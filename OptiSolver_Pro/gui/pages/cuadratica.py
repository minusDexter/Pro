import customtkinter as ctk
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class CuadraticaPage(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        self.grid_columnconfigure(0, weight=1)

        # ================= TITULO =================
        titulo = ctk.CTkLabel(
            self,
            text="Optimización Cuadrática Multivariable",
            font=("Segoe UI", 24, "bold")
        )
        titulo.grid(row=0, column=0, pady=10)

        # ================= INPUT =================
        self.funcion_entry = ctk.CTkEntry(
            self,
            width=500,
            placeholder_text="Ej: x**2 + y**2 - 4*x - 6*y"
        )
        self.funcion_entry.grid(row=1, column=0, pady=10)

        # ================= BOTON =================
        self.boton = ctk.CTkButton(
            self,
            text="Resolver",
            command=self.resolver
        )
        self.boton.grid(row=2, column=0, pady=10)

        # ================= SALIDA =================
        self.salida = ctk.CTkTextbox(self, width=850, height=500)
        self.salida.grid(row=3, column=0, pady=10)



    # ==================================================
    # VALIDACIÓN
    # ==================================================

    def validar_funcion(self, f):

        variables = sorted(list(f.free_symbols), key=lambda s: s.name)

        # ---------------- Sin variables ----------------

        if len(variables) == 0:

            self.salida.insert(
                "end",
                "=========================================\n"
                "ERROR DE VALIDACIÓN\n"
                "=========================================\n\n"
                "La función no contiene variables.\n\n"
                "Ingrese una función válida.\n"
            )

            return False

        # ---------------- Máximo 3 ----------------

        if len(variables) > 3:

            self.salida.insert(
                "end",
                "=========================================\n"
                "ERROR DE VALIDACIÓN\n"
                "=========================================\n\n"
                "Solo se permiten funciones\n"
                "de hasta tres variables.\n"
            )

            return False

        # ---------------- Variables permitidas ----------------

        permitidas = {"x", "y", "z"}

        for v in variables:

            if str(v) not in permitidas:

                self.salida.insert(
                    "end",
                    "=========================================\n"
                    "ERROR DE VALIDACIÓN\n"
                    "=========================================\n\n"
                    f"Variable no permitida: {v}\n\n"
                    "Solo se permiten:\n"
                    "x\n"
                    "y\n"
                    "z\n"
                )

                return False

        return True


    # ==================================================

    def resolver(self):

        self.salida.insert(
        "end",
        "=========================================\n"
        "OPTIMIZACIÓN CUADRÁTICA\n"
        "=========================================\n\n"
    )

        self.salida.delete("0.0", "end")

        try:
            funcion = self.funcion_entry.get().strip()

            if funcion == "":

                self.salida.insert(
                    "end",
                    "=========================================\n"
                    "ERROR DE VALIDACIÓN\n"
                    "=========================================\n\n"
                    "Debe ingresar una función objetivo.\n"
                )

                return

            f = sp.sympify(funcion)
            if not self.validar_funcion(f):
                return
            
            vars = sorted(list(f.free_symbols), key=lambda s: s.name)

            self.salida.insert("end", "==============================\n")
            self.salida.insert("end", "FUNCIÓN OBJETIVO\n")
            self.salida.insert("end", f"f = {f}\n")
            self.salida.insert("end", "==============================\n\n")

            sol = None

            # ==================================================
            # 1 VARIABLE
            # ==================================================
            if len(vars) == 1:

                x = vars[0]

                self.salida.insert("end", "CASO 1 VARIABLE\n\n")

                df = sp.diff(f, x)

                self.salida.insert("end", "PASO 1: derivar\n")
                self.salida.insert("end", f"df/dx = {df}\n\n")

                self.salida.insert("end", "PASO 2: igualar a cero\n")
                self.salida.insert("end", f"{df} = 0\n\n")

                sol = sp.solve(df, x)

                self.salida.insert("end", "PASO 3: solución\n")
                self.salida.insert("end", f"x = {sol}\n\n")

                self.salida.insert("end", "VERIFICACIÓN\n")
                for s in sol:
                    self.salida.insert("end", f"df({s}) = {df.subs(x, s)}\n")

                self.graficar_1d(f, x, sol)

            # ==================================================
            # 2 VARIABLES
            # ==================================================
            elif len(vars) == 2:

                x, y = vars

                self.salida.insert("end", "CASO 2 VARIABLES\n\n")

                fx = sp.diff(f, x)
                fy = sp.diff(f, y)

                self.salida.insert("end", "PASO 1: derivadas parciales\n")
                self.salida.insert("end", f"∂f/∂x = {fx}\n")
                self.salida.insert("end", f"∂f/∂y = {fy}\n\n")

                self.salida.insert("end", "PASO 2: sistema\n")
                self.salida.insert("end", f"{fx} = 0\n")
                self.salida.insert("end", f"{fy} = 0\n\n")

                sol = sp.solve([fx, fy], (x, y), dict=True)

                self.salida.insert("end", "PASO 3: solución\n\n")

                for i, s in enumerate(sol):
                    self.salida.insert("end", f"Solución {i+1}\n")
                    self.salida.insert("end", f"x = {s[x]}\n")
                    self.salida.insert("end", f"y = {s[y]}\n\n")

                    self.salida.insert("end", "VERIFICACIÓN\n")
                    self.salida.insert("end", f"fx = {fx.subs(s)}\n")
                    self.salida.insert("end", f"fy = {fy.subs(s)}\n\n")

                self.graficar_2d(f, x, y, sol)

            # ==================================================
            # 3 VARIABLES
            # ==================================================
            elif len(vars) == 3:

                x, y, z = vars

                self.salida.insert("end", "CASO 3 VARIABLES\n\n")

                fx = sp.diff(f, x)
                fy = sp.diff(f, y)
                fz = sp.diff(f, z)

                self.salida.insert("end", "PASO 1: derivadas parciales\n")
                self.salida.insert("end", f"fx = {fx}\n")
                self.salida.insert("end", f"fy = {fy}\n")
                self.salida.insert("end", f"fz = {fz}\n\n")

                self.salida.insert("end", "PASO 2: sistema\n")
                self.salida.insert("end", f"{fx} = 0\n")
                self.salida.insert("end", f"{fy} = 0\n")
                self.salida.insert("end", f"{fz} = 0\n\n")

                sol = sp.solve([fx, fy, fz], (x, y, z), dict=True)

                self.salida.insert("end", "PASO 3: solución\n\n")

                for i, s in enumerate(sol):
                    self.salida.insert("end", f"Solución {i+1}\n")
                    self.salida.insert("end", f"x = {s[x]}\n")
                    self.salida.insert("end", f"y = {s[y]}\n")
                    self.salida.insert("end", f"z = {s[z]}\n\n")

                    self.salida.insert("end", "VERIFICACIÓN\n")
                    self.salida.insert("end", f"fx = {fx.subs(s)}\n")
                    self.salida.insert("end", f"fy = {fy.subs(s)}\n")
                    self.salida.insert("end", f"fz = {fz.subs(s)}\n\n")

                self.graficar_3d(f, x, y, z, sol)

            else:
                self.salida.insert("end", "Máximo 3 variables\n")

        except Exception as e:
            self.salida.insert("end", f"Error: {str(e)}")

    # ==================================================
    # GRÁFICA 1D
    # ==================================================
    def graficar_1d(self, f, x, sol):

        win = ctk.CTkToplevel(self)
        win.title("Gráfica 1D")

        fig = plt.Figure()
        ax = fig.add_subplot(111)

        f_np = sp.lambdify(x, f, "numpy")
        X = np.linspace(-10, 10, 400)
        Y = f_np(X)

        ax.plot(X, Y)

        for s in sol:
            ax.plot(float(s), f_np(float(s)), 'ro')

        ax.set_title("Optimización 1D")

        canvas = FigureCanvasTkAgg(fig, master=win)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    # ==================================================
    # GRÁFICA 2D
    # ==================================================
    def graficar_2d(self, f, x, y, sol):

        win = ctk.CTkToplevel(self)
        win.title("Gráfica 2D")

        fig = plt.Figure()
        ax = fig.add_subplot(111)

        f_np = sp.lambdify((x, y), f, "numpy")

        X = np.linspace(-5, 5, 200)
        Y = np.linspace(-5, 5, 200)
        X, Y = np.meshgrid(X, Y)

        Z = f_np(X, Y)

        cont = ax.contour(X, Y, Z, levels=20)
        ax.clabel(cont)

        for s in sol:
            ax.plot(float(s[x]), float(s[y]), 'ro')

        ax.set_title("Optimización 2D")

        canvas = FigureCanvasTkAgg(fig, master=win)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    # ==================================================
    # GRÁFICA 3D
    # ==================================================
    def graficar_3d(self, f, x, y, z, sol):

        win = ctk.CTkToplevel(self)
        win.title("Gráfica 3D")

        fig = plt.Figure()
        ax = fig.add_subplot(111, projection='3d')

        f_np = sp.lambdify((x, y, z), f, "numpy")

        X = np.linspace(-3, 3, 30)
        Y = np.linspace(-3, 3, 30)
        X, Y = np.meshgrid(X, Y)

        Z = f_np(X, Y, 0)

        ax.plot_surface(X, Y, Z, alpha=0.7)

        for s in sol:
            ax.scatter(float(s[x]), float(s[y]), float(s[z]), color='red')

        ax.set_title("Optimización 3D")

        canvas = FigureCanvasTkAgg(fig, master=win)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)