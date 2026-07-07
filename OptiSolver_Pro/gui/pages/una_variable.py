import customtkinter as ctk
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt


class UnaVariablePage(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        self.grid_columnconfigure(0, weight=1)

        # ================= TITULO =================
        ctk.CTkLabel(
            self,
            text="Optimización - Una Variable",
            font=("Segoe UI", 26, "bold")
        ).grid(row=0, column=0, pady=10)

        # ================= FUNCION =================
        self.funcion_entry = ctk.CTkEntry(
            self,
            width=400,
            placeholder_text="f(x), ej: -x**2 + 4*x"
        )
        self.funcion_entry.grid(row=1, column=0, pady=5)

        # ================= MODO =================
        self.modo_combo = ctk.CTkComboBox(
            self,
            values=["Minimizar", "Maximizar"],
            width=200
        )
        self.modo_combo.set("Maximizar")
        self.modo_combo.grid(row=2, column=0, pady=5)

        # ================= X0 =================
        self.x0_entry = ctk.CTkEntry(
            self,
            width=200,
            placeholder_text="Ingresa x0 (ej: 1)"
        )
        self.x0_entry.grid(row=3, column=0, pady=5)
        self.x0_entry.grid(row=3, column=0, pady=5)


        # ================= TOLERANCIA =================
        self.tol_entry = ctk.CTkEntry(
            self,
            width=200,
            placeholder_text="Tolerancia (ej: 0.0001)"
        )
        self.tol_entry.grid(row=4, column=0, pady=5)

        # ================= INTERVALO =================
        frame = ctk.CTkFrame(self)
        frame.grid(row=5, column=0, pady=5)

        self.desde_entry = ctk.CTkEntry(frame, width=100)
        self.desde_entry.insert(0, "-10")
        self.desde_entry.grid(row=0, column=0, padx=5)

        self.hasta_entry = ctk.CTkEntry(frame, width=100)
        self.hasta_entry.insert(0, "10")
        self.hasta_entry.grid(row=0, column=1, padx=5)

        # ================= MÉTODO =================
        self.metodo_combo = ctk.CTkComboBox(
            self,
            values=[
                "Newton",
                "Descenso del gradiente",
                "Búsqueda dorada"
            ],
            width=250
        )

        self.metodo_combo.set("Newton")

        self.metodo_combo.grid(row=6, column=0, pady=5)

        # ================= BOTON =================
        ctk.CTkButton(
            self,
            text="Resolver",
            command=self.resolver
        ).grid(row=7, column=0, pady=10)

        # ================= SALIDA =================
        self.salida = ctk.CTkTextbox(self, width=750, height=300)
        self.salida.grid(row=8, column=0, pady=10)

    # ==================================================
    def resolver_newton(self, f, x, x0, desde, hasta, modo, tol):

        self.salida.insert("end", "ITERACIONES NEWTON (OPTIMIZACIÓN)\n")
        self.salida.insert("end", "---------------------------------\n\n")

        df = sp.diff(f, x)
        d2f = sp.diff(df, x)

        f_np = sp.lambdify(x, f, "numpy")

        for i in range(20):

            df_val = float(df.subs(x, x0))
            d2f_val = float(d2f.subs(x, x0))

            self.salida.insert("end", f"Iteración {i+1}:\n")
            self.salida.insert("end", f"   x_k = {x0:.6f}\n")
            self.salida.insert("end", f"   f'(x_k) = {df_val:.6f}\n")
            self.salida.insert("end", f"   f''(x_k) = {d2f_val:.6f}\n")

            if d2f_val == 0:
                self.salida.insert("end", "   Segunda derivada cero (stop)\n")
                break

            x1 = x0 - df_val / d2f_val

            self.salida.insert("end", f"   x_{i+1} = {x1:.6f}\n\n")

            if x1 < desde or x1 > hasta:
                self.salida.insert("end", "   Fuera del intervalo → stop\n")
                break

            if abs(x1 - x0) < tol:
                self.salida.insert("end", "   Convergencia alcanzada\n")
                x0 = x1
                break

            x0 = x1

        # ================= RESULTADO =================
        self.salida.insert("end", "\nRESULTADO FINAL\n")
        self.salida.insert("end", "---------------------------------\n")

        f_x0 = f_np(x0)

        self.salida.insert("end", f"Punto crítico: x = {x0:.6f}\n\n")

        # ================= CANDIDATOS =================
        f_a = f_np(desde)
        f_b = f_np(hasta)

        self.salida.insert("end", f"f(a) = {f_a:.6f}\n")
        self.salida.insert("end", f"f(b) = {f_b:.6f}\n")
        self.salida.insert("end", f"f(x*) = {f_x0:.6f}\n\n")

        candidatos = [
            (desde, f_a),
            (hasta, f_b),
            (x0, f_x0)
        ]

        # ================= MODO =================
        if modo == "Minimizar":
            mejor = min(candidatos, key=lambda t: t[1])
            self.salida.insert("end", "Modo: Minimización\n")
        else:
            mejor = max(candidatos, key=lambda t: t[1])
            self.salida.insert("end", "Modo: Maximización\n")

        self.salida.insert("end", "\nMEJOR SOLUCIÓN\n")
        self.salida.insert("end", "---------------------------------\n")
        self.salida.insert("end", f"x = {mejor[0]:.6f}\n")
        self.salida.insert("end", f"f(x) = {mejor[1]:.6f}\n")

        # ================= CLASIFICACIÓN =================
        second_val = float(d2f.subs(x, x0))

        self.salida.insert("end", "\nCLASIFICACIÓN\n")

        if abs(second_val) < 1e-6:
            self.salida.insert("end", "Tipo: INDETERMINADO\n")
        elif second_val > 0:
            self.salida.insert("end", "Tipo: MÍNIMO LOCAL\n")
        else:
            self.salida.insert("end", "Tipo: MÁXIMO LOCAL\n")

        # ================= GRÁFICA =================
        xs = np.linspace(desde, hasta, 400)
        ys = f_np(xs)

        fig, ax = plt.subplots()

        ax.plot(xs, ys, label="f(x)")
        ax.axvline(x0, color="red", linestyle="--", label="Newton x*")
        ax.axvline(desde, color="green")
        ax.axvline(hasta, color="green")

        ax.scatter([x0], [f_x0], color="red", zorder=5)

        ax.set_title("Newton - Optimización")
        ax.grid()
        ax.legend()

        plt.show()        

    # ==================================================
    def resolver_dorada(self, f, x, desde, hasta, modo, tol):

        print("Entró a búsqueda dorada")

        self.salida.insert("end", "MÉTODO DE BÚSQUEDA DORADA\n")
        self.salida.insert("end", "-------------------------\n\n")

        phi = (1 + np.sqrt(5)) / 2
        invphi = 1 / phi

        f_np = sp.lambdify(x, f, "numpy")

        # ================= PUNTOS INICIALES =================
        x1 = hasta - (hasta - desde) * invphi
        x2 = desde + (hasta - desde) * invphi

        f1 = f_np(x1)
        f2 = f_np(x2)

        self.salida.insert("end", f"a = {desde:.6f}\n")
        self.salida.insert("end", f"b = {hasta:.6f}\n")
        self.salida.insert("end", f"x1 = {x1:.6f}\n")
        self.salida.insert("end", f"x2 = {x2:.6f}\n")
        self.salida.insert("end", f"f(x1) = {f1:.6f}\n")
        self.salida.insert("end", f"f(x2) = {f2:.6f}\n\n")

        # ================= ITERACIONES =================
        iteracion = 1

        while abs(hasta - desde) > tol and iteracion <= 100:

            self.salida.insert("end", f"Iteración {iteracion}\n")

            if modo == "Minimizar":

                if f1 < f2:
                    hasta = x2
                else:
                    desde = x1

            else:  # Maximizar

                if f1 > f2:
                    hasta = x2
                else:
                    desde = x1

            # recalcular puntos
            x1 = hasta - (hasta - desde) * invphi
            x2 = desde + (hasta - desde) * invphi

            f1 = f_np(x1)
            f2 = f_np(x2)

            self.salida.insert("end", f"a = {desde:.6f}\n")
            self.salida.insert("end", f"b = {hasta:.6f}\n")
            self.salida.insert("end", f"x1 = {x1:.6f}\n")
            self.salida.insert("end", f"x2 = {x2:.6f}\n")
            self.salida.insert("end", f"f(x1) = {f1:.6f}\n")
            self.salida.insert("end", f"f(x2) = {f2:.6f}\n\n")

            iteracion += 1

        # ================= RESULTADO FINAL =================
        self.salida.insert("end", "RESULTADO FINAL\n")
        self.salida.insert("end", "----------------\n")

        x_opt = (desde + hasta) / 2
        f_opt = f_np(x_opt)

        self.salida.insert("end", f"x = {x_opt:.6f}\n")
        self.salida.insert("end", f"f(x = {f_opt:.6f}\n")

        self.salida.insert("end", "\nConvergencia alcanzada o límite de iteraciones\n")

        # ================= GRÁFICA =================

        xs = np.linspace(desde, hasta, 400)
        ys = f_np(xs)

        fig, ax = plt.subplots(figsize=(7, 5))

        ax.plot(xs, ys, label="f(x)")

        # intervalo final
        ax.axvline(desde, color="green", linestyle="--", label="a final")
        ax.axvline(hasta, color="green", linestyle="--", label="b final")

        # punto óptimo
        x_opt = (desde + hasta) / 2
        ax.axvline(x_opt, color="red", linestyle="--", label="x óptimo")

        ax.set_title("Búsqueda Dorada")
        ax.set_xlabel("x")
        ax.set_ylabel("f(x)")
        ax.grid()
        ax.legend()
        ax.scatter([x_opt], [f_np(x_opt)], color="red", zorder=5)

        plt.show()
    # ==================================================
    def resolver_gradiente(self, f, x, x0, desde, hasta, modo, tol):

        self.salida.insert("end", "MÉTODO: DESCENSO DEL GRADIENTE\n")
        self.salida.insert("end", "-----------------------------\n\n")

        df = sp.diff(f, x)
        f_np = sp.lambdify(x, f, "numpy")
        df_np = sp.lambdify(x, df, "numpy")

        alpha = 0.1  # paso (puedes luego hacerlo editable)

        iteracion = 1

        while True:

            grad = df_np(x0)

            self.salida.insert("end", f"Iteración {iteracion}\n")
            self.salida.insert("end", f"   x_k = {x0:.6f}\n")
            self.salida.insert("end", f"   f'(x_k) = {grad:.6f}\n")

            # actualización
            x1 = x0 - alpha * grad

            self.salida.insert("end", f"   x_{iteracion+1} = {x1:.6f}\n\n")

            # control intervalo
            if x1 < desde or x1 > hasta:
                self.salida.insert("end", "Fuera del intervalo → STOP\n")
                break

            # convergencia
            if abs(x1 - x0) < tol:
                self.salida.insert("end", "Convergencia alcanzada\n")
                x0 = x1
                break

            x0 = x1
            iteracion += 1

            if iteracion > 100:
                self.salida.insert("end", "Máximo de iteraciones alcanzado\n")
                break

        # ================= RESULTADO =================
        self.salida.insert("end", "\nRESULTADO FINAL\n")
        self.salida.insert("end", "----------------\n")

        f_x = f_np(x0)

        self.salida.insert("end", f"Punto crítico: x = {x0:.6f}\n")
        self.salida.insert("end", f"f(x) = {f_x:.6f}\n\n")

        # ================= CLASIFICACIÓN =================
        d2f = sp.diff(df, x)
        second = float(d2f.subs(x, x0))

        if second > 0:
            self.salida.insert("end", "Tipo: MÍNIMO LOCAL\n")
        elif second < 0:
            self.salida.insert("end", "Tipo: MÁXIMO LOCAL\n")
        else:
            self.salida.insert("end", "Tipo: INDETERMINADO\n")

        # ================= GRÁFICA =================
        xs = np.linspace(desde, hasta, 400)
        ys = f_np(xs)

        fig, ax = plt.subplots()

        ax.plot(xs, ys, label="f(x)")
        ax.axvline(x0, color="red", linestyle="--", label="x óptimo")
        ax.axvline(desde, color="green")
        ax.axvline(hasta, color="green")

        ax.set_title("Descenso del Gradiente")
        ax.grid()
        ax.legend()
        ax.scatter([x0], [f_np(x0)], color="red", zorder=5, label="Óptimo")
        plt.show()
    # ==================================================
    # ==================================================
    def resolver(self):

        self.salida.delete("0.0", "end")

        x = sp.Symbol('x')

        try:

            # ================= FUNCIÓN =================
            f = sp.sympify(self.funcion_entry.get())

            variables = f.free_symbols

            if len(variables) != 1 or x not in variables:
                self.salida.insert(
                    "end",
                    "Error: la función debe depender únicamente de x.\n"
                )
                return

            df = sp.diff(f, x)
            d2f = sp.diff(df, x)

            self.salida.insert("end", f"Función: {f}\n")
            self.salida.insert("end", f"Derivada: {df}\n")
            self.salida.insert("end", f"Segunda derivada: {d2f}\n\n")

            # ================= INTERVALO =================
            try:
                desde = float(self.desde_entry.get())
                hasta = float(self.hasta_entry.get())
            except:
                self.salida.insert(
                    "end",
                    "Error: intervalo no numérico.\n"
                )
                return

            if desde >= hasta:
                self.salida.insert(
                    "end",
                    "Error: intervalo inválido.\n"
                )
                return

            self.salida.insert(
                "end",
                f"Intervalo: [{desde}, {hasta}]\n\n"
            )

            # ================= TOLERANCIA =================
            try:
                tol = float(self.tol_entry.get())
            except:
                self.salida.insert(
                    "end",
                    "Error: tolerancia no válida.\n"
                )
                return

            if tol <= 0:
                self.salida.insert(
                    "end",
                    "Error: la tolerancia debe ser mayor que cero.\n"
                )
                return

            # ================= MODO Y MÉTODO =================
            modo = self.modo_combo.get()
            metodo = self.metodo_combo.get()

            # ==========================================================
            # MÉTODOS QUE NECESITAN x0
            # ==========================================================
            if metodo in ["Newton", "Descenso del gradiente"]:

                try:
                    x0 = float(self.x0_entry.get())
                except:
                    self.salida.insert(
                        "end",
                        "Error: x0 no numérico.\n"
                    )
                    return

                if not (desde <= x0 <= hasta):
                    self.salida.insert(
                        "end",
                        "Error: x0 fuera del intervalo.\n"
                    )
                    return

            # ================= EJECUTAR MÉTODO =================

            if metodo == "Newton":

                self.resolver_newton(
                    f,
                    x,
                    x0,
                    desde,
                    hasta,
                    modo,
                    tol
                )

            elif metodo == "Descenso del gradiente":

                self.resolver_gradiente(
                    f,
                    x,
                    x0,
                    desde,
                    hasta,
                    modo,
                    tol
                )

            elif metodo == "Búsqueda dorada":

                self.salida.insert(
                    "end",
                    "Nota: Búsqueda dorada no requiere x0 (se ignora este campo)\n\n"
                )

                self.resolver_dorada(
                    f,
                    x,
                    desde,
                    hasta,
                    modo,
                    tol
                )

            else:

                self.salida.insert(
                    "end",
                    "Método no implementado.\n"
                )

        except Exception as e:

            self.salida.insert(
                "end",
                f"Error general: {str(e)}"
            )