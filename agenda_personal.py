import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, date
import re

class AgendaPersonal:
    def __init__(self, root):
        """
        Inicializa la aplicación de Agenda Personal
        
        Args:
            root: Ventana principal de Tkinter
        """
        self.root = root
        self.root.title("Agenda Personal")
        self.root.geometry("800x600")
        
        # Lista para almacenar los eventos
        self.eventos = []
        
        # Configurar el estilo
        self.configurar_estilos()
        
        # Crear la interfaz
        self.crear_interfaz()
        
        # Cargar eventos de ejemplo (opcional)
        self.cargar_eventos_ejemplo()
    
    def configurar_estilos(self):
        """
        Configura los estilos visuales de la aplicación
        """
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configurar colores para el Treeview
        style.configure("Treeview", 
                       background="white",
                       foreground="black",
                       rowheight=25)
        style.map('Treeview', background=[('selected', '#0078d4')])

    def crear_interfaz(self):
        """
        Crea todos los componentes de la interfaz gráfica
        """
        # Frame principal que contiene todo
        main = ttk.Frame(self.root, padding="10")
        main.grid(row=0, column=0, sticky="nsew")
        
        # Configurar el grid para que se expanda
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main.columnconfigure(1, weight=1)
        main.rowconfigure(1, weight=1)
        
        # Título de la aplicación
        ttk.Label(main, text="📅 Agenda Personal", font=('Arial', 16, 'bold')).grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Frame para la entrada de datos (lado izquierdo)
        self.crear_frame_entrada(main)
        
        # Frame para la visualización de eventos (lado derecho)
        self.crear_frame_eventos(main)
        
        # Frame para los botones de acción (parte inferior)
        self.crear_frame_acciones(main)

    def crear_frame_entrada(self, parent):
        """
        Crea el frame con los campos de entrada de datos
        
        Args:
            parent: Frame padre donde se ubicará este frame
        """
        # Frame contenedor para la entrada de datos
        f = ttk.LabelFrame(parent, text="Nuevo Evento", padding="10")
        f.grid(row=1, column=0, sticky="n", padx=(0, 10))
        
        # Campo de fecha
        ttk.Label(f, text="Fecha (DD/MM/AAAA):").grid(row=0, column=0, sticky="w")
        self.fecha_var = tk.StringVar()
        ttk.Entry(f, textvariable=self.fecha_var, width=15).grid(row=0, column=1)
        
        # Botón de calendario (DatePicker alternativo)
        ttk.Button(f, text="📅", width=3, command=self.abrir_selector_fecha).grid(row=0, column=2)
        
        # Campo de hora
        ttk.Label(f, text="Hora (HH:MM):").grid(row=1, column=0, sticky="w")
        self.hora_var = tk.StringVar()
        ttk.Entry(f, textvariable=self.hora_var, width=15).grid(row=1, column=1)
        
        # Campo de descripción
        ttk.Label(f, text="Descripción:").grid(row=2, column=0, sticky="w")
        self.descripcion_var = tk.StringVar()
        ttk.Entry(f, textvariable=self.descripcion_var, width=30).grid(row=2, column=1, columnspan=2)
        
        # Campo de categoría (opcional)
        ttk.Label(f, text="Categoría:").grid(row=3, column=0, sticky="w")
        self.categoria_var = tk.StringVar()
        c = ttk.Combobox(f, textvariable=self.categoria_var, values=["Trabajo", "Personal", "Salud", "Estudio", "Otro"])
        c.grid(row=3, column=1, columnspan=2, sticky="ew")
        c.set("Personal")
        
        # Configurar el grid del frame de entrada
        f.columnconfigure(1, weight=1)

    def crear_frame_eventos(self, parent):
        """
        Crea el frame con la lista de eventos (TreeView)
        
        Args:
            parent: Frame padre donde se ubicará este frame
        """
        # Frame contenedor para la lista de eventos
        f = ttk.LabelFrame(parent, text="Eventos Programados", padding="10")
        f.grid(row=1, column=1, sticky="nsew")
        f.columnconfigure(0, weight=1)
        f.rowconfigure(0, weight=1)
        
        # Crear el TreeView
        cols = ('fecha', 'hora', 'descripcion', 'categoria')
        self.tree = ttk.Treeview(f, columns=cols, show='headings', height=15)
        
        # Configurar las columnas
        for col, w in zip(cols, [100, 80, 200, 100]):
            self.tree.heading(col, text=col.capitalize())
            self.tree.column(col, width=w)
        
        # Scrollbar vertical
        vsb = ttk.Scrollbar(f, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=vsb.set)
        
        # Scrollbar horizontal
        hsb = ttk.Scrollbar(f, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(xscrollcommand=hsb.set)
        
        # Ubicar el TreeView y scrollbars
        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")

    def crear_frame_acciones(self, parent):
        """
        Crea el frame con los botones de acción
        
        Args:
            parent: Frame padre donde se ubicará este frame
        """
        # Frame para los botones
        f = ttk.Frame(parent)
        f.grid(row=2, column=0, columnspan=2, pady=20)
        
        # Botón Agregar Evento
        ttk.Button(f, text="➕ Agregar Evento", command=self.agregar_evento).grid(row=0, column=0, padx=10)
        
        # Botón Eliminar Evento
        ttk.Button(f, text="🗑️ Eliminar Evento", command=self.eliminar_evento).grid(row=0, column=1, padx=10)
        
        # Botón Editar Evento
        ttk.Button(f, text="✏️ Editar Evento", command=self.editar_evento).grid(row=0, column=2, padx=10)
        
        # Botón Limpiar Campos
        ttk.Button(f, text="🧹 Limpiar", command=self.limpiar_campos).grid(row=0, column=3, padx=10)
        
        # Botón Salir
        ttk.Button(f, text="🚪 Salir", command=self.salir_aplicacion).grid(row=0, column=4, padx=10)

    def abrir_selector_fecha(self):
        """
        Abre un diálogo simple para seleccionar fecha
        """
        d = tk.Toplevel(self.root)
        d.title("Selector de Fecha")
        d.geometry("300x200")
        d.transient(self.root)
        d.grab_set()
        
        ttk.Label(d, text="Seleccionar Fecha", font=('Arial', 12, 'bold')).pack(pady=10)
        
        f = ttk.Frame(d)
        f.pack(pady=20)
        
        dia_var, mes_var, año_var = tk.StringVar(), tk.StringVar(), tk.StringVar()
        ttk.Label(f, text="Día:").grid(row=0, column=0); ttk.Spinbox(f, from_=1, to=31, textvariable=dia_var, width=5).grid(row=0, column=1)
        ttk.Label(f, text="Mes:").grid(row=0, column=2); ttk.Spinbox(f, from_=1, to=12, textvariable=mes_var, width=5).grid(row=0, column=3)
        ttk.Label(f, text="Año:").grid(row=0, column=4); ttk.Spinbox(f, from_=2024, to=2030, textvariable=año_var, width=8).grid(row=0, column=5)
        
        # Establecer fecha actual por defecto
        hoy = date.today()
        dia_var.set(str(hoy.day)); mes_var.set(str(hoy.month)); año_var.set(str(hoy.year))
        
        def confirmar():
            try:
                fecha = f"{int(dia_var.get()):02d}/{int(mes_var.get()):02d}/{int(año_var.get())}"
                self.fecha_var.set(fecha)
                d.destroy()
            except:
                messagebox.showerror("Error", "Valores inválidos")
        
        b = ttk.Frame(d); b.pack(pady=20)
        ttk.Button(b, text="Confirmar", command=confirmar).pack(side=tk.LEFT, padx=10)
        ttk.Button(b, text="Cancelar", command=d.destroy).pack(side=tk.LEFT, padx=10)

    def validar_fecha(self, s):
        """
        Valida el formato de fecha DD/MM/AAAA
        
        Args:
            fecha_str: String con la fecha a validar
            
        Returns:
            bool: True si la fecha es válida, False en caso contrario
        """
        if not re.match(r'^\d{2}/\d{2}/\d{4}$', s): return False
        try: datetime.strptime(s, '%d/%m/%Y'); return True
        except: return False

    def validar_hora(self, s):
        """
        Valida el formato de hora HH:MM
        
        Args:
            hora_str: String con la hora a validar
            
        Returns:
            bool: True si la hora es válida, False en caso contrario
        """
        if not re.match(r'^\d{2}:\d{2}$', s): return False
        try: h, m = map(int, s.split(':')); return 0 <= h <= 23 and 0 <= m <= 59
        except: return False

    def agregar_evento(self):
        """
        Agrega un nuevo evento a la lista
        """
        fecha, hora, desc, cat = self.fecha_var.get().strip(), self.hora_var.get().strip(), self.descripcion_var.get().strip(), self.categoria_var.get().strip()
        if not fecha or not hora or not desc: messagebox.showerror("Error", "Complete todos los campos obligatorios"); return
        if not self.validar_fecha(fecha): messagebox.showerror("Error", "Formato de fecha inválido"); return
        if not self.validar_hora(hora): messagebox.showerror("Error", "Formato de hora inválido"); return
        self.eventos.append({'fecha': fecha, 'hora': hora, 'descripcion': desc, 'categoria': cat or 'Personal'})
        self.actualizar_treeview(); self.limpiar_campos()
        messagebox.showinfo("Éxito", "Evento agregado correctamente")

    def eliminar_evento(self):
        """
        Elimina el evento seleccionado de la lista
        """
        sel = self.tree.selection()
        if not sel: messagebox.showwarning("Advertencia", "Seleccione un evento para eliminar"); return
        if messagebox.askyesno("Confirmar", "¿Eliminar este evento?"):
            del self.eventos[self.tree.index(sel[0])]
            self.actualizar_treeview()
            messagebox.showinfo("Éxito", "Evento eliminado correctamente")

    def editar_evento(self):
        """
        Permite editar el evento seleccionado
        """
        sel = self.tree.selection()
        if not sel: messagebox.showwarning("Advertencia", "Seleccione un evento para editar"); return
        idx = self.tree.index(sel[0])
        ev = self.eventos[idx]
        self.fecha_var.set(ev['fecha'])
        self.hora_var.set(ev['hora'])
        self.descripcion_var.set(ev['descripcion'])
        self.categoria_var.set(ev['categoria'])
        del self.eventos[idx]
        self.actualizar_treeview()
        messagebox.showinfo("Editar", "Modifique y presione 'Agregar Evento'")

    def limpiar_campos(self):
        """
        Limpia todos los campos de entrada
        """
        self.fecha_var.set(""); self.hora_var.set(""); self.descripcion_var.set(""); self.categoria_var.set("Personal")

    def actualizar_treeview(self):
        """
        Actualiza la visualización del TreeView con los eventos actuales
        """
        # Limpiar el TreeView
        for i in self.tree.get_children(): self.tree.delete(i)
        
        # Ordenar eventos por fecha y hora
        for ev in sorted(self.eventos, key=lambda x: (datetime.strptime(x['fecha'], '%d/%m/%Y'), datetime.strptime(x['hora'], '%H:%M'))):
            self.tree.insert('', tk.END, values=(ev['fecha'], ev['hora'], ev['descripcion'], ev['categoria']))

    def cargar_eventos_ejemplo(self):
        """
        Carga algunos eventos de ejemplo para demostrar la funcionalidad
        """
        self.eventos.extend([
            {'fecha': '25/09/2025', 'hora': '09:00', 'descripcion': 'Reunión de trabajo', 'categoria': 'Trabajo'},
            {'fecha': '26/09/2025', 'hora': '14:30', 'descripcion': 'Cita médica', 'categoria': 'Salud'},
            {'fecha': '27/09/2025', 'hora': '19:00', 'descripcion': 'Cena con amigos', 'categoria': 'Personal'}
        ])
        self.actualizar_treeview()

    def salir_aplicacion(self):
        """
        Cierra la aplicación con confirmación
        """
        if messagebox.askyesno("Salir", "¿Salir de la aplicación?"): self.root.quit()

def main():
    """
    Función principal que inicia la aplicación
    """
    # Crear la ventana principal
    root = tk.Tk()
    
    # Crear la aplicación
    app = AgendaPersonal(root)
    
    # Configurar el protocolo de cierre de ventana
    root.protocol("WM_DELETE_WINDOW", app.salir_aplicacion)
    
    # Iniciar el bucle principal de la interfaz
    root.mainloop()

# Ejecutar la aplicación si este archivo es ejecutado directamente
if __name__ == "__main__":
    main()