import sqlite3
import os
import tkinter as tk
from tkinter import messagebox, ttk

DB_FILE = 'agenda.db'

# Inicializar base de datos con campo "asistio"
def inicializar_bd():
    crear_tabla = not os.path.exists(DB_FILE)

    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    if crear_tabla:
        cursor.execute('''
            CREATE TABLE citas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                fecha TEXT NOT NULL,
                hora TEXT NOT NULL,
                descripcion TEXT,
                asistio TEXT DEFAULT 'No'
            )
        ''')
    else:
        # Añadir columna 'asistio' si no existe (para actualizaciones)
        try:
            cursor.execute("ALTER TABLE citas ADD COLUMN asistio TEXT DEFAULT 'No'")
            conn.commit()
        except sqlite3.OperationalError:
            pass  # Ya existe

    conn.close()

# Guardar cita con asistencia
def guardar_cita(nombre, fecha, hora, descripcion, asistio, ventana):
    if not (nombre and fecha and hora):
        messagebox.showwarning("Campos incompletos", "Nombre, fecha y hora son obligatorios.")
        return

    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO citas (nombre, fecha, hora, descripcion, asistio)
        VALUES (?, ?, ?, ?, ?)
    """, (nombre, fecha, hora, descripcion, asistio))
    conn.commit()
    conn.close()
    ventana.destroy()
    messagebox.showinfo("Cita guardada", "✅ La cita fue guardada exitosamente.")
    cargar_citas()

# Ventana para nueva cita
def abrir_ventana_configuracion():
    ventana = tk.Toplevel(root)
    ventana.title("Nueva Cita")
    ventana.geometry("350x360")
    ventana.configure(bg="#f7f7f7")

    campos = [
        ("Nombre", ""),
        ("Fecha (YYYY-MM-DD)", ""),
        ("Hora (HH:MM)", ""),
        ("Descripción", "")
    ]
    entradas = {}

    for label_text, default in campos:
        frame = tk.Frame(ventana, bg="#f7f7f7")
        frame.pack(fill="x", pady=5, padx=10)
        tk.Label(frame, text=label_text, bg="#f7f7f7", font=("Segoe UI", 10)).pack(anchor="w")
        entry = tk.Entry(frame, font=("Segoe UI", 10))
        entry.insert(0, default)
        entry.pack(fill="x", padx=5)
        entradas[label_text] = entry

    # Desplegable para asistencia
    frame_asistio = tk.Frame(ventana, bg="#f7f7f7")
    frame_asistio.pack(fill="x", pady=5, padx=10)
    tk.Label(frame_asistio, text="¿Asistió?", bg="#f7f7f7", font=("Segoe UI", 10)).pack(anchor="w")
    asistio_var = tk.StringVar(value="No")
    asistio_combo = ttk.Combobox(frame_asistio, textvariable=asistio_var, values=["Sí", "No"], state="readonly")
    asistio_combo.pack(fill="x", padx=5)

    # Botón guardar
    tk.Button(
        ventana,
        text="💾 Guardar Cita",
        command=lambda: guardar_cita(
            entradas["Nombre"].get(),
            entradas["Fecha"].get(),
            entradas["Hora (HH:MM)"].get(),
            entradas["Descripción"].get(),
            asistio_var.get(),
            ventana
        ),
        bg="#4CAF50",
        fg="white",
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        padx=10,
        pady=5
    ).pack(pady=15)

# Cargar citas en tabla
def cargar_citas():
    for row in tree.get_children():
        tree.delete(row)

    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM citas ORDER BY fecha, hora")
    citas = cursor.fetchall()
    conn.close()

    for cita in citas:
        tree.insert("", "end", values=cita)

# Eliminar cita
def eliminar_cita():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Seleccionar cita", "Selecciona una cita para eliminar.")
        return

    cita_id = tree.item(selected, 'values')[0]
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM citas WHERE id = ?", (cita_id,))
    conn.commit()
    conn.close()
    cargar_citas()
    messagebox.showinfo("Cita eliminada", "🗑 Cita eliminada exitosamente.")

# ----------- Interfaz principal -----------
inicializar_bd()
root = tk.Tk()
root.title("🗓 Agenda de Citas")
root.geometry("750x500")
root.configure(bg="#f0f0f0")

# Estilo
style = ttk.Style()
style.theme_use("default")
style.configure("Treeview", background="white", foreground="black", rowheight=25, fieldbackground="white", font=("Segoe UI", 10))
style.configure("Treeview.Heading", background="#3f51b5", foreground="white", font=("Segoe UI", 10, "bold"))

# Título
tk.Label(root, text="Agenda de Citas", font=("Segoe UI", 16, "bold"), bg="#f0f0f0").pack(pady=10)

# Botones
frame_botones = tk.Frame(root, bg="#f0f0f0")
frame_botones.pack(pady=5)

tk.Button(frame_botones, text="➕ Agregar Cita", command=abrir_ventana_configuracion,
          bg="#2196F3", fg="white", font=("Segoe UI", 10, "bold"), padx=10, pady=5, relief="flat").pack(side="left", padx=10)

tk.Button(frame_botones, text="🗑 Eliminar Cita", command=eliminar_cita,
          bg="#F44336", fg="white", font=("Segoe UI", 10, "bold"), padx=10, pady=5, relief="flat").pack(side="left", padx=10)

# Tabla
columns = ("ID", "Nombre", "Fecha", "Hora", "Descripción", "Asistió")
tree = ttk.Treeview(root, columns=columns, show="headings", height=15)
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=100 if col != "Descripción" else 180)

tree.pack(expand=True, fill="both", padx=20, pady=10)

cargar_citas()
root.mainloop()