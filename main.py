import tkinter as tk
from tkinter import ttk, messagebox
from database import obtener_programas, matricular_estudiante, verificar_dni, obtener_matriculados, buscar_por_dni, borrar_estudiante

class SistemaMatricula:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Matrícula - Instituto Ilave")
        self.root.geometry("520x520")
        self.root.configure(bg="#f0f8ff")

        # Variables
        self.nombre_var = tk.StringVar()
        self.dni_var = tk.StringVar()
        self.programa_var = tk.StringVar()
        self.semestre_var = tk.IntVar(value=2)

        self.crear_widgets()

    def crear_widgets(self):
        tk.Label(self.root, text="Sistema de Matrícula", font=("Arial", 16, "bold"), bg="#f0f8ff").pack(pady=10)

        # Nombre
        tk.Label(self.root, text="Nombre completo:", bg="#f0f8ff").pack(anchor="w", padx=20)
        tk.Entry(self.root, textvariable=self.nombre_var, width=40).pack(pady=5, padx=20)

        # DNI
        tk.Label(self.root, text="DNI (sin puntos):", bg="#f0f8ff").pack(anchor="w", padx=20)
        tk.Entry(self.root, textvariable=self.dni_var, width=40).pack(pady=5, padx=20)

        # Programa
        tk.Label(self.root, text="Programa de estudio:", bg="#f0f8ff").pack(anchor="w", padx=20)
        programas = obtener_programas()
        nombres_programas = [p[1] for p in programas]
        self.programa_ids = {p[1]: p[0] for p in programas}
        self.programa_combo = ttk.Combobox(self.root, textvariable=self.programa_var, values=nombres_programas, state="readonly", width=38)
        self.programa_combo.pack(pady=5, padx=20)

        # Semestre SOLO 2, 4 y 6
        tk.Label(self.root, text="Semestre (2, 4, 6):", bg="#f0f8ff").pack(anchor="w", padx=20)
        tk.Spinbox(self.root, values=(2, 4, 6), textvariable=self.semestre_var, width=38).pack(pady=5, padx=20)

        # Botones principales
        tk.Button(self.root, text="Matricular", command=self.matricular,
                bg="#3E57E2", fg="white", width=20).pack(pady=15)

        tk.Button(self.root, text="Ver Matriculados", command=self.ver_matriculados,
                bg="#673AB7", fg="white", width=20).pack()

        tk.Button(self.root, text="Buscar por DNI", command=self.buscar_dni,
                bg="#2196F3", fg="white", width=20).pack(pady=10)

    def matricular(self):
        nombre = self.nombre_var.get().strip()
        dni = self.dni_var.get().strip()
        programa_nombre = self.programa_var.get()
        semestre = self.semestre_var.get()

        if not nombre or not dni or not programa_nombre:
            messagebox.showerror("Error", "Todos los campos son obligatorios.")
            return

        if len(dni) != 8 or not dni.isdigit():
            messagebox.showerror("Error", "El DNI debe tener 8 dígitos numéricos.")
            return

        if verificar_dni(dni):
            messagebox.showwarning("Advertencia", "Este DNI ya está matriculado.")
            return

        try:
            programa_id = self.programa_ids[programa_nombre]
            estudiante_id = matricular_estudiante(nombre, dni, programa_id, semestre)
            messagebox.showinfo("Éxito", f"¡Matrícula realizada! ID del estudiante: {estudiante_id}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo matricular: {str(e)}")

    # ------------------------------------------------------
    # VENTANA DE MATRÍCULAS + BOTÓN DE ELIMINAR
    # ------------------------------------------------------
    def ver_matriculados(self):
        ventana = tk.Toplevel(self.root)
        ventana.title("Estudiantes Matriculados")
        ventana.geometry("750x450")

        columnas = ("ID", "Nombre", "DNI", "Programa", "Semestre", "Pagado")

        tabla = ttk.Treeview(ventana, columns=columnas, show="headings")
        tabla.pack(fill="both", expand=True)

        for col in columnas:
            tabla.heading(col, text=col)
            tabla.column(col, width=120)

        # Obtener datos ORDENADOS (ya corregido en database.py)
        estudiantes = obtener_matriculados()

        for est in estudiantes:
            tabla.insert("", "end", values=(
                est[0], est[1], est[2], est[3], est[4],
                "Sí" if est[5] else "No"
            ))

        # ------------------------------------------------------
        # BOTÓN PARA ELIMINAR REGISTRO SELECCIONADO
        # ------------------------------------------------------
        def eliminar_seleccionado():
            seleccion = tabla.selection()
            if not seleccion:
                messagebox.showwarning("Advertencia", "Seleccione un estudiante para eliminar.")
                return

            item = tabla.item(seleccion[0])
            estudiante_id = item["values"][0]

            confirmar = messagebox.askyesno("Confirmar", "¿Seguro que desea eliminar este registro?")
            if not confirmar:
                return

            if borrar_estudiante(estudiante_id):
                tabla.delete(seleccion[0])
                messagebox.showinfo("Eliminado", "Estudiante eliminado correctamente.")
            else:
                messagebox.showerror("Error", "No se pudo eliminar el registro.")

        tk.Button(ventana, text="Eliminar Registro", bg="#D32F2F", fg="white",
                command=eliminar_seleccionado).pack(pady=10)

    # ------------------------------------------------------
    # BUSCAR DNI
    # ------------------------------------------------------
    def buscar_dni(self):
        ventana = tk.Toplevel(self.root)
        ventana.title("Buscar Estudiante por DNI")
        ventana.geometry("350x200")

        tk.Label(ventana, text="Ingrese DNI:", font=("Arial", 12)).pack(pady=10)
        dni_var = tk.StringVar()

        tk.Entry(ventana, textvariable=dni_var, width=25).pack()

        def realizar_busqueda():
            dni = dni_var.get().strip()

            if len(dni) != 8 or not dni.isdigit():
                messagebox.showerror("Error", "El DNI debe tener 8 dígitos numéricos.")
                return

            estudiante = buscar_por_dni(dni)

            if estudiante:
                info = f"""
ID: {estudiante[0]}
Nombre: {estudiante[1]}
DNI: {estudiante[2]}
Programa: {estudiante[3]}
Semestre: {estudiante[4]}
Matrícula Pagada: {"Sí" if estudiante[5] else "No"}
"""
                messagebox.showinfo("Resultado", info)
            else:
                messagebox.showwarning("Sin resultados", "No existe ningún estudiante con ese DNI.")

        tk.Button(ventana, text="Buscar", command=realizar_busqueda,
                bg="#203BB4", fg="white").pack(pady=10)


if __name__ == "__main__":
    root = tk.Tk()
    app = SistemaMatricula(root)
    root.mainloop()


