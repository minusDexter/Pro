import customtkinter as ctk
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt


class VariasVariablesPage(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        # ================= LAYOUT =================
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(7, weight=1)

        self.modo = 2

        # ---------------- TITULO ----------------
        titulo = ctk.CTkLabel(
            self,
            text="OptiSolver - Optimización Multivariable",
            font=("Segoe UI", 24, "bold")
        )
        titulo.grid(row=0, column=0, pady=10)

        # ---------------- FUNCION ----------------
        self.funcion_entry = ctk.CTkEntry(
            self,
            width=500,
            placeholder_text="f(x), f(x,y), f(x,y,z)"
        )
        self.funcion_entry.grid(row=1, column=0, pady=5)

        # ---------------- SELECTOR ----------------
        self.vars_selector = ctk.CTkOptionMenu(
            self,
            values=["1", "2", "3"],
            command=self.cambiar_modo
        )
        self.vars_selector.set("2")
        self.vars_selector.grid(row=2, column=0, pady=5)

        # ---------------- INPUTS ----------------
        self.x0_entry = ctk.CTkEntry(self, placeholder_text="x0")
        self.x0_entry.grid(row=3, column=0, pady=3)

        self.y0_entry = ctk.CTkEntry(self, placeholder_text="y0")
        self.y0_entry.grid(row=4, column=0, pady=3)

        self.z0_entry = ctk.CTkEntry(self, placeholder_text="z0 (solo 3 vars)")
        self.z0_entry.grid(row=5, column=0, pady=3)

        # ---------------- BOTON ----------------
        self.boton = ctk.CTkButton(
            self,
            text="Resolver",
            command=self.resolver
        )
        self.boton.grid(row=6, column=0, pady=10)

        # ---------------- SALIDA ----------------
        self.salida = ctk.CTkTextbox(self, width=800, height=250)
        self.salida.grid(row=7, column=0, pady=10, sticky="nsew")

    # ==================================================

    def cambiar_modo(self, value):
        self.modo = int(value)


    # ==================================================
    # VALIDAR VARIABLES
    # ==================================================

    def validar_variables(self, f):

        x, y, z = sp.symbols("x y z")

        variables = sorted(list(f.free_symbols), key=lambda s: s.name)

        # Función sin variables
        if len(variables) == 0:

            self.salida.insert(
                "end",
                "=========================================\n"
                "ERROR DE VALIDACIÓN\n"
                "=========================================\n\n"
                "La función ingresada no contiene variables.\n\n"
                "Ingrese una función válida.\n"
            )

            return False

        # Variables permitidas
        permitidas = {"x", "y", "z"}

        for v in variables:

            if str(v) not in permitidas:

                self.salida.insert(
                    "end",
                    "=========================================\n"
                    "ERROR DE VALIDACIÓN\n"
                    "=========================================\n\n"
                    f"Variable no permitida: {v}\n\n"
                    "Solo se permiten las variables:\n"
                    "x, y, z\n"
                )

                return False

        # Según el modo seleccionado

        if self.modo == 1:

            if len(variables) != 1 or str(variables[0]) != "x":

                self.salida.insert(
                    "end",
                    "=========================================\n"
                    "ERROR DE VALIDACIÓN\n"
                    "=========================================\n\n"
                    "Seleccionó el modo de UNA variable.\n\n"
                    "Debe ingresar únicamente la variable x.\n\n"
                    "Ejemplo:\n"
                    "x**2 + 5*x + 1\n"
                )

                return False

        elif self.modo == 2:

            nombres = {str(v) for v in variables}

            if nombres != {"x", "y"}:

                self.salida.insert(
                    "end",
                    "=========================================\n"
                    "ERROR DE VALIDACIÓN\n"
                    "=========================================\n\n"
                    "Seleccionó el modo de DOS variables.\n\n"
                    "La función debe contener únicamente:\n"
                    "x\n"
                    "y\n\n"
                    "Ejemplo:\n"
                    "x**2 + y**2\n"
                )

                return False

        elif self.modo == 3:

            nombres = {str(v) for v in variables}

            if nombres != {"x", "y", "z"}:

                self.salida.insert(
                    "end",
                    "=========================================\n"
                    "ERROR DE VALIDACIÓN\n"
                    "=========================================\n\n"
                    "Seleccionó el modo de TRES variables.\n\n"
                    "La función debe contener:\n"
                    "x\n"
                    "y\n"
                    "z\n\n"
                    "Ejemplo:\n"
                    "x**2+y**2+z**2\n"
                )

                return False

        return True


    # ==================================================

    def resolver(self):

        self.salida.delete("0.0", "end")

        try:
            funcion = self.funcion_entry.get().strip()

            if funcion == "":

                self.salida.insert(
                    "end",
                    "=========================================\n"
                    "ERROR DE VALIDACIÓN\n"
                    "=========================================\n\n"
                    "Debe ingresar una función matemática.\n"
                )

                return

            f = sp.sympify(funcion)

            if not self.validar_variables(f):
                return

            if self.modo == 1:
                self.gradiente_1d()
            elif self.modo == 2:
                self.gradiente_2d()
            elif self.modo == 3:
                self.gradiente_3d()

        except Exception as e:
            self.salida.insert("end", f"Error: {str(e)}")

    # ==================================================
    # 1 VARIABLE
    # ==================================================

    def gradiente_1d(self):

        self.salida.insert(
            "end",
            "=========================================\n"
            "OPTIMIZACIÓN DE UNA VARIABLE\n"
            "=========================================\n\n"
        )

        x = sp.Symbol('x')
        f = sp.sympify(self.funcion_entry.get())
        df = sp.diff(f, x)

        x0 = float(self.x0_entry.get())

        for i in range(20):
            fx = float(f.subs(x, x0))
            dfx = float(df.subs(x, x0))

            if dfx == 0:
                break

            x1 = x0 - fx / dfx

            self.salida.insert("end", f"Iter {i+1}: x={x1:.5f}\n")
            x0 = x1

        self.salida.insert("end", f"\nResultado: x={x0:.5f}\n")

        self.graficar_1d(f, x, x0)

    # ==================================================
    # 2 VARIABLES
    # ==================================================

    def gradiente_2d(self):

        self.salida.insert(
            "end",
            "=========================================\n"
            "OPTIMIZACIÓN DE DOS VARIABLES\n"
            "=========================================\n\n"
        )

        x, y = sp.symbols('x y')
        f = sp.sympify(self.funcion_entry.get())

        fx = sp.diff(f, x)
        fy = sp.diff(f, y)

        x0 = float(self.x0_entry.get())
        y0 = float(self.y0_entry.get())

        alpha = 0.05  # mejor estabilidad

        self.salida.insert("end", f"f(x,y): {f}\n\n")

        for i in range(100):

            gx = float(fx.subs({x: x0, y: y0}))
            gy = float(fy.subs({x: x0, y: y0}))

            # criterio de parada (IMPORTANTE)
            if abs(gx) < 1e-6 and abs(gy) < 1e-6:
                self.salida.insert("end", "\nConvergencia alcanzada\n")
                break

            x1 = x0 - alpha * gx
            y1 = y0 - alpha * gy

            self.salida.insert(
                "end",
                f"Iter {i+1}: x={x1:.5f}, y={y1:.5f}\n"
            )

            x0, y0 = x1, y1

        self.salida.insert(
            "end",
            f"\nResultado final:\nx={x0:.5f}, y={y0:.5f}\n"
        )

        self.graficar_2d(f, x, y, x0, y0)

    # ==================================================
    # 3 VARIABLES
    # ==================================================

    def gradiente_3d(self):


        self.salida.insert(
            "end",
            "=========================================\n"
            "OPTIMIZACIÓN DE TRES VARIABLES\n"
            "=========================================\n\n"
        )

        x, y, z = sp.symbols('x y z')
        f = sp.sympify(self.funcion_entry.get())

        fx = sp.diff(f, x)
        fy = sp.diff(f, y)
        fz = sp.diff(f, z)

        x0 = float(self.x0_entry.get())
        y0 = float(self.y0_entry.get())
        z0 = float(self.z0_entry.get())

        alpha = 0.1

        for i in range(25):

            gx = float(fx.subs({x: x0, y: y0, z: z0}))
            gy = float(fy.subs({x: x0, y: y0, z: z0}))
            gz = float(fz.subs({x: x0, y: y0, z: z0}))

            x0 -= alpha * gx
            y0 -= alpha * gy
            z0 -= alpha * gz

            self.salida.insert(
                "end",
                f"Iter {i+1}: x={x0:.4f}, y={y0:.4f}, z={z0:.4f}\n"
            )

        self.salida.insert("end", f"\nResultado: ({x0:.5f},{y0:.5f},{z0:.5f})\n")

        self.graficar_3d(f, x, y, z, x0, y0, z0)

    # ==================================================
    # GRAFICAS
    # ==================================================

    def graficar_1d(self, f, x, x0):

        f_np = sp.lambdify(x, f, "numpy")

        X = np.linspace(-10, 10, 400)
        Y = f_np(X)

        fig, ax = plt.subplots()

        ax.plot(X, Y)
        ax.axvline(x0, color='red', linestyle='--')

        ax.set_title("Optimización 1D")
        ax.grid()

        plt.show()

    # --------------------------------------------------

    def graficar_2d(self, f, x, y, x0, y0):

        f_np = sp.lambdify((x, y), f, "numpy")

        X = np.linspace(-5, 5, 100)
        Y = np.linspace(-5, 5, 100)
        X, Y = np.meshgrid(X, Y)

        Z = f_np(X, Y)

        fig = plt.figure()
        ax = fig.add_subplot(111, projection='3d')

        ax.plot_surface(X, Y, Z, cmap="viridis", alpha=0.85)

        z0 = float(f.subs({x: x0, y: y0}))
        ax.scatter([x0], [y0], [z0], color="red", s=80)

        ax.set_title("Optimización 2D")

        plt.show()

    # --------------------------------------------------

    def graficar_3d(self, f, x, y, z, x0, y0, z0):

        f_np = sp.lambdify((x, y, z), f, "numpy")

        X = np.linspace(-5, 5, 40)
        Y = np.linspace(-5, 5, 40)
        X, Y = np.meshgrid(X, Y)

        Z = f_np(X, Y, z0)  # corte en z fijo

        fig = plt.figure()
        ax = fig.add_subplot(111, projection='3d')

        ax.plot_surface(X, Y, Z, cmap="viridis", alpha=0.85)

        ax.scatter(x0, y0, f_np(x0, y0, z0), color="red", s=100)

        ax.set_title(f"Corte 3D (z = {z0:.2f})")

        plt.show()