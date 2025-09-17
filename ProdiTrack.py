import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from tkcalendar import DateEntry
import os
from tkinter import filedialog
from PIL import Image, ImageTk

# Crear la ventana principal
root = tk.Tk()
root.geometry('900x850')
root.title("Proditrack")

# Crear el widget Notebook (pestañas)
notebook = ttk.Notebook(root)

# Frames para las pestañas
tab1 = ttk.Frame(notebook)
tab2 = ttk.Frame(notebook)
tab3 = ttk.Frame(notebook)
tab4 = ttk.Frame(notebook)
tab5 = ttk.Frame(notebook)
tab6 = ttk.Frame(notebook)
tab7 = ttk.Frame(notebook)
tab8 = ttk.Frame(notebook)
tab9 = ttk.Frame(notebook)
tab10 = ttk.Frame(notebook)

# Añadir las pestañas al Notebook
notebook.add(tab1, text="alertas")
notebook.add(tab2, text="configurtacion sistema")
notebook.add(tab3, text="metas produccion")
notebook.add(tab4, text="movimientos inventario")
notebook.add(tab5, text="novedades")
notebook.add(tab6, text="productos")
notebook.add(tab7, text="registro produccion")
notebook.add(tab8, text="roles")
notebook.add(tab9, text="turnos")
notebook.add(tab10, text="usuarios")

# Empaquetar el Notebook para que se muestre en la ventana
notebook.pack(expand=True, fill="both")


# =================== FUNCIONES DE VALIDACIÓN GLOBALES ===================
# Función para validar entrada numérica (permite campo vacío)
def validate_numeric_input(action, value_if_allowed):
    if action == '1':  # Insert
        if value_if_allowed == "":  # Permite campo vacío
            return True
        return value_if_allowed.isdigit()  # Solo números
    return True

# Función para validar entrada decimal (permite campo vacío)
def validate_decimal_input(action, value_if_allowed):
    if action == '1':  # Insert
        if value_if_allowed == "":  # Permite campo vacío
            return True
        try:
            float(value_if_allowed)  # Permite números decimales
            return True
        except ValueError:
            return False
    return True
# Función para validar entrada alfanumérica (permite campo vacío)
def validate_alphanumeric_input(action, value_if_allowed):
    if action == '1':
        if value_if_allowed == "":
            return True
        return value_if_allowed.isalnum()
    return True

# Función para validar entrada de texto (permite letras, espacios y campo vacío)
def validate_text_input(action, value_if_allowed):
    if action == '1':
        if value_if_allowed == "":
            return True
        return all(c.isalpha() or c.isspace() for c in value_if_allowed)
    return True

# Función para validar hora en formato HH:MM (permite campo vacío)
def validate_time_input(action, value_if_allowed):
    if action == '1':  # Si se está insertando texto
        if value_if_allowed == "":
            return True
        import re
        return bool(re.match(r'^([01]\d|2[0-3]):([0-5]\d)?$', value_if_allowed))
    return True

# Función para validar email (permite campo vacío y formato básico)
def validate_email_input(action, value_if_allowed):
    import re
    if action == '1':  # Si se está insertando texto
        if value_if_allowed == "":
            return True
        # Validación básica de email
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        return re.match(pattern, value_if_allowed) is not None
    return True

# Función para validar teléfono (solo dígitos, permite campo vacío)
def validate_phone_input(action, value_if_allowed):
    if action == '1':  # Si se está insertando texto
        return value_if_allowed.isdigit() or value_if_allowed == ""
    return True

# Registrar las funciones de validación una sola vez
vcmd_numeric = (root.register(validate_numeric_input), '%d', '%P')
vcmd_decimal = (root.register(validate_decimal_input), '%d', '%P')
vcmd_alphanumeric = (root.register(validate_alphanumeric_input), '%d', '%P')
vcmd_text = (root.register(validate_text_input), '%d', '%P')
vcmd_time = (root.register(validate_time_input), '%d', '%P')
vcmd_email = (root.register(validate_email_input), '%d', '%P')
vcmd_phone = (root.register(validate_phone_input), '%d', '%P')



# FUNCIONES PARA ALERTAS
def save_alerta():
    messagebox.showinfo("Guardar", "Producto guardado correctamente")

def update_alerta():
    messagebox.showinfo("Actualizar", "Producto actualizado correctamente")

def delete_alerta():
    if messagebox.askyesno("Eliminar", "¿Está seguro de eliminar este producto?"):
        messagebox.showinfo("Eliminar", "Producto eliminado correctamente")

def clear_alerta_form():
    # Limpiar todos los campos de la pestaña Products
    prod_ale_id.delete(0, tk.END)
    ale_tipo_alerta.delete(0, tk.END)
    ale_titulo.delete(0, tk.END)
    ale_mensaje.delete(0, tk.END)
    ale_usuario_id.delete(0, tk.END)
    ale_rol_id.delete(0, tk.END)
    ale_leida.delete(0, tk.END)
    ale_fecha_expiracion.delete(0, tk.END)
    ale_metadata.delete(0, tk.END)
    ale_created_at.delete(0, tk.END)

#CONTENIDO DE LA PESTAÑA 1 ALERTAS
# TITULO
titulo = tk.Label(tab1,text="ALERTAS",font=("Arial", 16, "bold"),fg="green")
titulo.pack(pady=20)

#FRAME PARA CONTENER EL FORMULARIO
form_frame_alertas = tk.Frame(tab1)
form_frame_alertas.pack(pady=20, anchor="w", padx=50)

# Variables con prefijo 'ale_' para evitar conflictos
# fila1: ale_Id
tk.Label(form_frame_alertas, text="ID:", font=("Arial", 12)).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
prod_ale_id = tk.Entry(form_frame_alertas, width=25, font=("Arial", 12), relief="solid", bd=1)
prod_ale_id.grid(row=1, column=1, sticky="w", pady=10)
prod_ale_id.config(validate='key', validatecommand=vcmd_numeric)

# fila2: ale_tipo_alerta
tk.Label(form_frame_alertas, text="Tipo Alerta:", font=("Arial", 12)).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
ale_tipo_alerta = tk.Entry(form_frame_alertas, width=25, font=("Arial", 12), relief="solid", bd=1)
ale_tipo_alerta.grid(row=2, column=1, sticky="w", pady=10)

# fila3: ale_titulo
tk.Label(form_frame_alertas, text="Título:", font=("Arial", 12)).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
ale_titulo = tk.Entry(form_frame_alertas, width=25, font=("Arial", 12), relief="solid", bd=1)
ale_titulo.grid(row=3, column=1, sticky="w", pady=10)

# fila4: ale_mensaje
tk.Label(form_frame_alertas, text="Mensaje:", font=("Arial", 12)).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
ale_mensaje = tk.Entry(form_frame_alertas, width=25, font=("Arial", 12), relief="solid", bd=1)
ale_mensaje.grid(row=4, column=1, sticky="w", pady=10)

# fila5: ale_usuario_id
tk.Label(form_frame_alertas, text="Usuario ID:", font=("Arial", 12)).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
ale_usuario_id = tk.Entry(form_frame_alertas, width=25, font=("Arial", 12), relief="solid", bd=1)
ale_usuario_id.grid(row=5, column=1, sticky="w", pady=10)
ale_usuario_id.config(validate='key', validatecommand=vcmd_numeric)

# fila6: ale_rol_id
tk.Label(form_frame_alertas, text="Rol ID:", font=("Arial", 12)).grid(row=6, column=0, sticky="w", padx=(0, 10), pady=10)
ale_rol_id = tk.Entry(form_frame_alertas, width=25, font=("Arial", 12), relief="solid", bd=1)
ale_rol_id.grid(row=6, column=1, sticky="w", pady=10)
ale_rol_id.config(validate='key', validatecommand=vcmd_numeric)

# fila7: ale_leida
tk.Label(form_frame_alertas, text="Leída (0/1):", font=("Arial", 12)).grid(row=7, column=0, sticky="w", padx=(0, 10), pady=10)
ale_leida = tk.Entry(form_frame_alertas, width=25, font=("Arial", 12), relief="solid", bd=1)
ale_leida.grid(row=7, column=1, sticky="w", pady=10)
ale_leida.config(validate='key', validatecommand=vcmd_numeric)

# fila8: ale_fecha_expiracion
tk.Label(form_frame_alertas, text="Fecha Expiración:", font=("Arial", 12)).grid(row=8, column=0, sticky="w", padx=(0, 10), pady=10)
ale_fecha_expiracion = DateEntry(form_frame_alertas, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
ale_fecha_expiracion.grid(row=8, column=1, sticky="w", pady=10)

# fila9: ale_metadata
tk.Label(form_frame_alertas, text="Metadata:", font=("Arial", 12)).grid(row=9, column=0, sticky="w", padx=(0, 10), pady=10)
ale_metadata = tk.Entry(form_frame_alertas, width=25, font=("Arial", 12), relief="solid", bd=1)
ale_metadata.grid(row=9, column=1, sticky="w", pady=10)

# fila10: ale_created_at
tk.Label(form_frame_alertas, text="Created At:", font=("Arial", 12)).grid(row=10, column=0, sticky="w", padx=(0, 10), pady=10)
ale_created_at = DateEntry(form_frame_alertas, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
ale_created_at.grid(row=10, column=1, sticky="w", pady=10)

#FRAME PARA BOTONES DE ALERTAS
button_frame_alertas = tk.Frame(tab1)
button_frame_alertas.pack(pady=20)

#BOTONES DE ACCCION PARA ALERTAS
btn_save_alertas = tk.Button(button_frame_alertas, text="Guardar", font=("Arial", 12), bg="blue", fg="white", command=save_alerta)
btn_save_alertas.grid(row=0, column=0, padx=10)

btn_update_alertas = tk.Button(button_frame_alertas, text="Actualizar", font=("Arial", 12), bg="orange", fg="white", command=update_alerta)
btn_update_alertas.grid(row=0, column=1, padx=10)

btn_delete_alertas = tk.Button(button_frame_alertas, text="Eliminar", font=("Arial", 12), bg="red", fg="white", command=delete_alerta)
btn_delete_alertas.grid(row=0, column=2, padx=10)

btn_clear_alertas = tk.Button(button_frame_alertas, text="Limpiar", font=("Arial", 12), bg="gray", fg="white", command=clear_alerta_form)
btn_clear_alertas.grid(row=0, column=3, padx=10)

# FUNCIONES PARA CONFIGURACION SISTEMA
def save_configuracion():
    messagebox.showinfo("Guardar", "Configuración guardada correctamente")
def update_configuracion():
    messagebox.showinfo("Actualizar", "Configuración actualizada correctamente")
def delete_configuracion():
    if messagebox.askyesno("Eliminar", "¿Está seguro de eliminar esta configuración?"):
        messagebox.showinfo("Eliminar", "Configuración eliminada correctamente")
def clear_configuracion_form():
    # Limpiar todos los campos de la pestaña Configuración Sistema
    conf_sis_id.delete(0, tk.END)
    conf_sis_clave.delete(0, tk.END)
    conf_sis_valor.delete(0, tk.END)
    conf_sis_descripcion.delete(0, tk.END)
    conf_sis_tipo.delete(0, tk.END)
    conf_sis_categoria.delete(0, tk.END)
    conf_sis_update_by.delete(0, tk.END)
    conf_sis_created_at.delete(0, tk.END)
    conf_sis_updated_at.delete(0, tk.END)

#CONTENIDO DE LA PESTAÑA 2 CONFIGURACION SISTEMA
# TITULO
titulo = tk.Label(tab2,text="CONFIGURACIÓN SISTEMA",font=("Arial", 16, "bold"),fg="green")
titulo.pack(pady=20)

#FRAME PARA CONTENER EL FORMULARIO
form_frame_configuracion = tk.Frame(tab2)
form_frame_configuracion.pack(pady=20, anchor="w", padx=50)

# Variables con prefijo 'conf_sis_' para evitar conflictos

# fila1: conf_sis_id
tk.Label(form_frame_configuracion, text="ID:", font=("Arial", 12)).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
conf_sis_id = tk.Entry(form_frame_configuracion, width=25, font=("Arial", 12), relief="solid", bd=1)
conf_sis_id.grid(row=1, column=1, sticky="w", pady=10)
conf_sis_id.config(validate='key', validatecommand=vcmd_numeric)

# fila2: conf_sis_clave
tk.Label(form_frame_configuracion, text="Clave:", font=("Arial", 12)).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
conf_sis_clave = tk.Entry(form_frame_configuracion, width=25, font=("Arial", 12), relief="solid", bd=1)
conf_sis_clave.grid(row=2, column=1, sticky="w", pady=10)

# fila3: conf_sis_valor
tk.Label(form_frame_configuracion, text="Valor:", font=("Arial", 12)).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
conf_sis_valor = tk.Entry(form_frame_configuracion, width=25, font=("Arial", 12), relief="solid", bd=1)
conf_sis_valor.grid(row=3, column=1, sticky="w", pady=10)

# fila4: conf_sis_descripcion
tk.Label(form_frame_configuracion, text="Descripción:", font=("Arial", 12)).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
conf_sis_descripcion = tk.Entry(form_frame_configuracion, width=25, font=("Arial", 12), relief="solid", bd=1)
conf_sis_descripcion.grid(row=4, column=1, sticky="w", pady=10)

# fila5: conf_sis_tipo
tk.Label(form_frame_configuracion, text="Tipo:", font=("Arial", 12)).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
conf_sis_tipo = tk.Entry(form_frame_configuracion, width=25, font=("Arial", 12), relief="solid", bd=1)
conf_sis_tipo.grid(row=5, column=1, sticky="w", pady=10)

# fila6: conf_sis_categoria
tk.Label(form_frame_configuracion, text="Categoría:", font=("Arial", 12)).grid(row=6, column=0, sticky="w", padx=(0, 10), pady=10)
conf_sis_categoria = tk.Entry(form_frame_configuracion, width=25, font=("Arial", 12), relief="solid", bd=1)
conf_sis_categoria.grid(row=6, column=1, sticky="w", pady=10)

# fila7: conf_sis_update_by
tk.Label(form_frame_configuracion, text="Update By:", font=("Arial", 12)).grid(row=7, column=0, sticky="w", padx=(0, 10), pady=10)
conf_sis_update_by = tk.Entry(form_frame_configuracion, width=25, font=("Arial", 12), relief="solid", bd=1)
conf_sis_update_by.grid(row=7, column=1, sticky="w", pady=10)
conf_sis_update_by.config(validate='key', validatecommand=vcmd_numeric)

# fila8: conf_sis_created_at
tk.Label(form_frame_configuracion, text="Created At:", font=("Arial", 12)).grid(row=8, column=0, sticky="w", padx=(0, 10), pady=10)
conf_sis_created_at = DateEntry(form_frame_configuracion, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
conf_sis_created_at.grid(row=8, column=1, sticky="w", pady=10)

# fila9: conf_sis_updated_at
tk.Label(form_frame_configuracion, text="Updated At:", font=("Arial", 12)).grid(row=9, column=0, sticky="w", padx=(0, 10), pady=10)
conf_sis_updated_at = DateEntry(form_frame_configuracion, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
conf_sis_updated_at.grid(row=9, column=1, sticky="w", pady=10)

#FRAME PARA BOTONES DE CONFIGURACION SISTEMA
button_frame_configuracion = tk.Frame(tab2)
button_frame_configuracion.pack(pady=20)

#BOTONES DE ACCCION PARA CONFIGURACION SISTEMA
btn_save_configuracion = tk.Button(button_frame_configuracion, text="Guardar", font=("Arial", 12), bg="blue", fg="white", command=save_configuracion)
btn_save_configuracion.grid(row=0, column=0, padx=10)

btn_update_configuracion = tk.Button(button_frame_configuracion, text="Actualizar", font=("Arial", 12), bg="orange", fg="white", command=update_configuracion)
btn_update_configuracion.grid(row=0, column=1, padx=10)

btn_delete_configuracion = tk.Button(button_frame_configuracion, text="Eliminar", font=("Arial", 12), bg="red", fg="white", command=delete_configuracion)
btn_delete_configuracion.grid(row=0, column=2, padx=10)

btn_clear_configuracion = tk.Button(button_frame_configuracion, text="Limpiar", font=("Arial", 12), bg="gray", fg="white", command=clear_configuracion_form)
btn_clear_configuracion.grid(row=0, column=3, padx=10)

# FUNCIONES PARA METAS PRODUCCION
def save_meta_produccion():
    messagebox.showinfo("Guardar", "Meta de producción guardada correctamente")
def update_meta_produccion():
    messagebox.showinfo("Actualizar", "Meta de producción actualizada correctamente")
def delete_meta_produccion():
    if messagebox.askyesno("Eliminar", "¿Está seguro de eliminar esta meta de producción?"):
        messagebox.showinfo("Eliminar", "Meta de producción eliminada correctamente")
def clear_meta_produccion_form():
    # Limpiar todos los campos de la pestaña Metas Producción
    meta_prod_id.delete(0, tk.END)
    meta_prod_producto_id.delete(0, tk.END)
    meta_prod_turno_id.delete(0, tk.END)
    meta_prod_meta_diaria.delete(0, tk.END)
    meta_prod_meta_semanal.delete(0, tk.END)
    meta_prod_meta_mensual.delete(0, tk.END)
    meta_prod_fecha_inicio.delete(0, tk.END)
    meta_prod_fecha_fin.delete(0, tk.END)
    meta_prod_activo.delete(0, tk.END)
    meta_prod_created_at.delete(0, tk.END)
    meta_prod_updated_at.delete(0, tk.END)

#CONTENIDO DE LA PESTAÑA 3 METAS PRODUCCION
# TITULO
titulo = tk.Label(tab3,text="METAS PRODUCCIÓN",font=("Arial", 16, "bold"),fg="green")
titulo.pack(pady=20)
#FRAME PARA CONTENER EL FORMULARIO
form_frame_meta_produccion = tk.Frame(tab3)
form_frame_meta_produccion.pack(pady=20, anchor="w", padx=50)

# Variables con prefijo 'meta_prod_' para evitar conflictos

# fila1: meta_prod_id
tk.Label(form_frame_meta_produccion, text="ID:", font=("Arial", 12)).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
meta_prod_id = tk.Entry(form_frame_meta_produccion, width=25, font=("Arial", 12), relief="solid", bd=1)
meta_prod_id.grid(row=1, column=1, sticky="w", pady=10)
meta_prod_id.config(validate='key', validatecommand=vcmd_numeric)

# fila2: meta_prod_producto_id
tk.Label(form_frame_meta_produccion, text="Producto ID:", font=("Arial", 12)).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
meta_prod_producto_id = tk.Entry(form_frame_meta_produccion, width=25, font=("Arial", 12), relief="solid", bd=1)
meta_prod_producto_id.grid(row=2, column=1, sticky="w", pady=10)
meta_prod_producto_id.config(validate='key', validatecommand=vcmd_numeric)

# fila3: meta_prod_turno_id
tk.Label(form_frame_meta_produccion, text="Turno ID:", font=("Arial", 12)).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
meta_prod_turno_id = tk.Entry(form_frame_meta_produccion, width=25, font=("Arial", 12), relief="solid", bd=1)
meta_prod_turno_id.grid(row=3, column=1, sticky="w", pady=10)
meta_prod_turno_id.config(validate='key', validatecommand=vcmd_numeric)

# fila4: meta_prod_meta_diaria
tk.Label(form_frame_meta_produccion, text="Meta Diaria:", font=("Arial", 12)).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
meta_prod_meta_diaria = tk.Entry(form_frame_meta_produccion, width=25, font=("Arial", 12), relief="solid", bd=1)
meta_prod_meta_diaria.grid(row=4, column=1, sticky="w", pady=10)
meta_prod_meta_diaria.config(validate='key', validatecommand=vcmd_numeric)

# fila5: meta_prod_meta_semanal
tk.Label(form_frame_meta_produccion, text="Meta Semanal:", font=("Arial", 12)).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
meta_prod_meta_semanal = tk.Entry(form_frame_meta_produccion, width=25, font=("Arial", 12), relief="solid", bd=1)
meta_prod_meta_semanal.grid(row=5, column=1, sticky="w", pady=10)
meta_prod_meta_semanal.config(validate='key', validatecommand=vcmd_numeric)

# fila6: meta_prod_meta_mensual
tk.Label(form_frame_meta_produccion, text="Meta Mensual:", font=("Arial", 12)).grid(row=6, column=0, sticky="w", padx=(0, 10), pady=10)
meta_prod_meta_mensual = tk.Entry(form_frame_meta_produccion, width=25, font=("Arial", 12), relief="solid", bd=1)
meta_prod_meta_mensual.grid(row=6, column=1, sticky="w", pady=10)
meta_prod_meta_mensual.config(validate='key', validatecommand=vcmd_numeric)

# fila7: meta_prod_fecha_inicio
tk.Label(form_frame_meta_produccion, text="Fecha Inicio:", font=("Arial", 12)).grid(row=7, column=0, sticky="w", padx=(0, 10), pady=10)
meta_prod_fecha_inicio = DateEntry(form_frame_meta_produccion, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
meta_prod_fecha_inicio.grid(row=7, column=1, sticky="w", pady=10)

# fila8: meta_prod_fecha_fin
tk.Label(form_frame_meta_produccion, text="Fecha Fin:", font=("Arial", 12)).grid(row=8, column=0, sticky="w", padx=(0, 10), pady=10)
meta_prod_fecha_fin = DateEntry(form_frame_meta_produccion, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
meta_prod_fecha_fin.grid(row=8, column=1, sticky="w", pady=10)

# fila9: meta_prod_activo
tk.Label(form_frame_meta_produccion, text="Activo (0/1):", font=("Arial", 12)).grid(row=9, column=0, sticky="w", padx=(0, 10), pady=10)
meta_prod_activo = tk.Entry(form_frame_meta_produccion, width=25, font=("Arial", 12), relief="solid", bd=1)
meta_prod_activo.grid(row=9, column=1, sticky="w", pady=10)
meta_prod_activo.config(validate='key', validatecommand=vcmd_numeric)

# fila10: meta_prod_created_at
tk.Label(form_frame_meta_produccion, text="Created At:", font=("Arial", 12)).grid(row=10, column=0, sticky="w", padx=(0, 10), pady=10)
meta_prod_created_at = DateEntry(form_frame_meta_produccion, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
meta_prod_created_at.grid(row=10, column=1, sticky="w", pady=10)

# fila11: meta_prod_updated_at
tk.Label(form_frame_meta_produccion, text="Updated At:", font=("Arial", 12)).grid(row=11, column=0, sticky="w", padx=(0, 10), pady=10)
meta_prod_updated_at = DateEntry(form_frame_meta_produccion, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
meta_prod_updated_at.grid(row=11, column=1, sticky="w", pady=10)


#FRAME PARA BOTONES DE METAS PRODUCCION
button_frame_meta_produccion = tk.Frame(tab3)
button_frame_meta_produccion.pack(pady=20)
#BOTONES DE ACCCION PARA METAS PRODUCCION
btn_save_meta_produccion = tk.Button(button_frame_meta_produccion, text="Guardar", font=("Arial", 12), bg="blue", fg="white", command=save_meta_produccion)
btn_save_meta_produccion.grid(row=0, column=0, padx=10)

btn_update_meta_produccion = tk.Button(button_frame_meta_produccion, text="Actualizar", font=("Arial", 12), bg="orange", fg="white", command=update_meta_produccion)
btn_update_meta_produccion.grid(row=0, column=1, padx=10)

btn_delete_meta_produccion = tk.Button(button_frame_meta_produccion, text="Eliminar", font=("Arial", 12), bg="red", fg="white", command=delete_meta_produccion)
btn_delete_meta_produccion.grid(row=0, column=2, padx=10)

btn_clear_meta_produccion = tk.Button(button_frame_meta_produccion, text="Limpiar", font=("Arial", 12), bg="gray", fg="white", command=clear_meta_produccion_form)
btn_clear_meta_produccion.grid(row=0, column=3, padx=10)

# FUNCIONES PARA MOVIMIENTOS INVENTARIO
def save_movimiento_inventario():
    messagebox.showinfo("Guardar", "Movimiento de inventario guardado correctamente")
def update_movimiento_inventario():
    messagebox.showinfo("Actualizar", "Movimiento de inventario actualizado correctamente")
def delete_movimiento_inventario():
    if messagebox.askyesno("Eliminar", "¿Está seguro de eliminar este movimiento de inventario?"):
        messagebox.showinfo("Eliminar", "Movimiento de inventario eliminado correctamente")
def clear_movimiento_inventario_form():
    # Limpiar todos los campos de la pestaña Movimientos Inventario
    mov_inv_id.delete(0, tk.END)
    mov_inv_producto_id.delete(0, tk.END)
    mov_inv_tipo_movimiento.delete(0, tk.END)
    mov_inv_cantidad.delete(0, tk.END)
    mov_inv_stock_anterior.delete(0, tk.END)
    mov_inv_stock_nuevo.delete(0, tk.END)
    mov_inv_motivo.delete(0, tk.END)
    mov_inv_usuario_id.delete(0, tk.END)
    mov_inv_registro_produccion_id.delete(0, tk.END)
    mov_inv_created_at.delete(0, tk.END)


#CONTENIDO DE LA PESTAÑA 4 MOVIMIENTOS INVENTARIO
# TITULO
titulo = tk.Label(tab4,text="MOVIMIENTOS INVENTARIO",font=("Arial", 16, "bold"),fg="green")
titulo.pack(pady=20)
#FRAME PARA CONTENER EL FORMULARIO
form_frame_movimiento_inventario = tk.Frame(tab4)
form_frame_movimiento_inventario.pack(pady=20, anchor="w", padx=50)


# Variables con prefijo 'mov_inv_' para evitar conflictos

# fila1: mov_inv_id
tk.Label(form_frame_movimiento_inventario, text="ID:", font=("Arial", 12)).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
mov_inv_id = tk.Entry(form_frame_movimiento_inventario, width=25, font=("Arial", 12), relief="solid", bd=1)
mov_inv_id.grid(row=1, column=1, sticky="w", pady=10)
mov_inv_id.config(validate='key', validatecommand=vcmd_numeric)

# fila2: mov_inv_producto_id
tk.Label(form_frame_movimiento_inventario, text="Producto ID:", font=("Arial", 12)).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
mov_inv_producto_id = tk.Entry(form_frame_movimiento_inventario, width=25, font=("Arial", 12), relief="solid", bd=1)
mov_inv_producto_id.grid(row=2, column=1, sticky="w", pady=10)
mov_inv_producto_id.config(validate='key', validatecommand=vcmd_numeric)

# fila3: mov_inv_tipo_movimiento
tk.Label(form_frame_movimiento_inventario, text="Tipo Movimiento:", font=("Arial", 12)).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
mov_inv_tipo_movimiento = tk.Entry(form_frame_movimiento_inventario, width=25, font=("Arial", 12), relief="solid", bd=1)
mov_inv_tipo_movimiento.grid(row=3, column=1, sticky="w", pady=10)

# fila4: mov_inv_cantidad
tk.Label(form_frame_movimiento_inventario, text="Cantidad:", font=("Arial", 12)).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
mov_inv_cantidad = tk.Entry(form_frame_movimiento_inventario, width=25, font=("Arial", 12), relief="solid", bd=1)
mov_inv_cantidad.grid(row=4, column=1, sticky="w", pady=10)
mov_inv_cantidad.config(validate='key', validatecommand=vcmd_numeric)

# fila5: mov_inv_stock_anterior
tk.Label(form_frame_movimiento_inventario, text="Stock Anterior:", font=("Arial", 12)).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
mov_inv_stock_anterior = tk.Entry(form_frame_movimiento_inventario, width=25, font=("Arial", 12), relief="solid", bd=1)
mov_inv_stock_anterior.grid(row=5, column=1, sticky="w", pady=10)
mov_inv_stock_anterior.config(validate='key', validatecommand=vcmd_numeric)

# fila6: mov_inv_stock_nuevo
tk.Label(form_frame_movimiento_inventario, text="Stock Nuevo:", font=("Arial", 12)).grid(row=6, column=0, sticky="w", padx=(0, 10), pady=10)
mov_inv_stock_nuevo = tk.Entry(form_frame_movimiento_inventario, width=25, font=("Arial", 12), relief="solid", bd=1)
mov_inv_stock_nuevo.grid(row=6, column=1, sticky="w", pady=10)
mov_inv_stock_nuevo.config(validate='key', validatecommand=vcmd_numeric)

# fila7: mov_inv_motivo
tk.Label(form_frame_movimiento_inventario, text="Motivo:", font=("Arial", 12)).grid(row=7, column=0, sticky="w", padx=(0, 10), pady=10)
mov_inv_motivo = tk.Entry(form_frame_movimiento_inventario, width=25, font=("Arial", 12), relief="solid", bd=1)
mov_inv_motivo.grid(row=7, column=1, sticky="w", pady=10)

# fila8: mov_inv_usuario_id
tk.Label(form_frame_movimiento_inventario, text="Usuario ID:", font=("Arial", 12)).grid(row=8, column=0, sticky="w", padx=(0, 10), pady=10)
mov_inv_usuario_id = tk.Entry(form_frame_movimiento_inventario, width=25, font=("Arial", 12), relief="solid", bd=1)
mov_inv_usuario_id.grid(row=8, column=1, sticky="w", pady=10)
mov_inv_usuario_id.config(validate='key', validatecommand=vcmd_numeric)

# fila9: mov_inv_registro_produccion_id
tk.Label(form_frame_movimiento_inventario, text="Registro Producción ID:", font=("Arial", 12)).grid(row=9, column=0, sticky="w", padx=(0, 10), pady=10)
mov_inv_registro_produccion_id = tk.Entry(form_frame_movimiento_inventario, width=25, font=("Arial", 12), relief="solid", bd=1)
mov_inv_registro_produccion_id.grid(row=9, column=1, sticky="w", pady=10)
mov_inv_registro_produccion_id.config(validate='key', validatecommand=vcmd_numeric)

# fila10: mov_inv_created_at
tk.Label(form_frame_movimiento_inventario, text="Created At:", font=("Arial", 12)).grid(row=10, column=0, sticky="w", padx=(0, 10), pady=10)
mov_inv_created_at = DateEntry(form_frame_movimiento_inventario, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
mov_inv_created_at.grid(row=10, column=1, sticky="w", pady=10)
#FRAME PARA BOTONES DE MOVIMIENTOS INVENTARIO
button_frame_movimiento_inventario = tk.Frame(tab4)
button_frame_movimiento_inventario.pack(pady=20)

#BOTONES DE ACCCION PARA MOVIMIENTOS INVENTARIO
btn_save_movimiento_inventario = tk.Button(button_frame_movimiento_inventario, text="Guardar", font=("Arial", 12), bg="blue", fg="white", command=save_movimiento_inventario)
btn_save_movimiento_inventario.grid(row=0, column=0, padx=10)

btn_update_movimiento_inventario = tk.Button(button_frame_movimiento_inventario, text="Actualizar", font=("Arial", 12), bg="orange", fg="white", command=update_movimiento_inventario)
btn_update_movimiento_inventario.grid(row=0, column=1, padx=10)

btn_delete_movimiento_inventario = tk.Button(button_frame_movimiento_inventario, text="Eliminar", font=("Arial", 12), bg="red", fg="white", command=delete_movimiento_inventario)
btn_delete_movimiento_inventario.grid(row=0, column=2, padx=10)

btn_clear_movimiento_inventario = tk.Button(button_frame_movimiento_inventario, text="Limpiar", font=("Arial", 12), bg="gray", fg="white", command=clear_movimiento_inventario_form)
btn_clear_movimiento_inventario.grid(row=0, column=3, padx=10)

# FUNCIONES PARA NOVEDADES
def save_novedad():
    messagebox.showinfo("Guardar", "Novedad guardada correctamente")
def update_novedad():
    messagebox.showinfo("Actualizar", "Novedad actualizada correctamente")
def delete_novedad():
    if messagebox.askyesno("Eliminar", "¿Está seguro de eliminar esta novedad?"):
        messagebox.showinfo("Eliminar", "Novedad eliminada correctamente")
def clear_novedad_form():
    # Limpiar todos los campos de la pestaña Novedades
    nov_id.delete(0, tk.END)
    nov_ususario_id.delete(0, tk.END)
    nov_turno_id.delete(0, tk.END)
    nov_tipo_novedad.delete(0, tk.END)
    nov_titulo.delete(0, tk.END)
    nov_descripcion.delete(0, tk.END)
    nov_prioridad.delete(0, tk.END)
    nov_estado.delete(0, tk.END)
    nov_fecha_novedad.delete(0, tk.END)
    nov_supervisor_id.delete(0, tk.END)
    nov_fecha_autorizacion.delete(0, tk.END)
    nov_comentarios_supervisor.delete(0, tk.END)
    nov_created_at.delete(0, tk.END)
    nov_updated_at.delete(0, tk.END)

#CONTENIDO DE LA PESTAÑA 5 NOVEDADES
# TITULO
titulo = tk.Label(tab5,text="NOVEDADES",font=("Arial", 16, "bold"),fg="green")
titulo.pack(pady=20)

#FRAME PARA CONTENER EL FORMULARIO
form_frame_novedad = tk.Frame(tab5)
form_frame_novedad.pack(pady=20, anchor="w", padx=50)

# Variables con prefijo 'nov_' para evitar conflictos
# fila1: nov_id
tk.Label(form_frame_novedad, text="ID:", font=("Arial", 12)).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
nov_id = tk.Entry(form_frame_novedad, width=25, font=("Arial", 12), relief="solid", bd=1)
nov_id.grid(row=1, column=1, sticky="w", pady=10)
nov_id.config(validate='key', validatecommand=vcmd_numeric)

# fila2: nov_ususario_id
tk.Label(form_frame_novedad, text="Usuario ID:", font=("Arial", 12)).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
nov_ususario_id = tk.Entry(form_frame_novedad, width=25, font=("Arial", 12), relief="solid", bd=1)
nov_ususario_id.grid(row=2, column=1, sticky="w", pady=10)
nov_ususario_id.config(validate='key', validatecommand=vcmd_numeric)

# fila3: nov_turno_id
tk.Label(form_frame_novedad, text="Turno ID:", font=("Arial", 12)).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
nov_turno_id = tk.Entry(form_frame_novedad, width=25, font=("Arial", 12), relief="solid", bd=1)
nov_turno_id.grid(row=3, column=1, sticky="w", pady=10)
nov_turno_id.config(validate='key', validatecommand=vcmd_numeric)

# fila4: nov_tipo_novedad
tk.Label(form_frame_novedad, text="Tipo Novedad:", font=("Arial", 12)).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
nov_tipo_novedad = tk.Entry(form_frame_novedad, width=25, font=("Arial", 12), relief="solid", bd=1)
nov_tipo_novedad.grid(row=4, column=1, sticky="w", pady=10)

# fila5: nov_titulo
tk.Label(form_frame_novedad, text="Título:", font=("Arial", 12)).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
nov_titulo = tk.Entry(form_frame_novedad, width=25, font=("Arial", 12), relief="solid", bd=1)
nov_titulo.grid(row=5, column=1, sticky="w", pady=10)

# fila6: nov_descripcion
tk.Label(form_frame_novedad, text="Descripción:", font=("Arial", 12)).grid(row=6, column=0, sticky="w", padx=(0, 10), pady=10)
nov_descripcion = tk.Entry(form_frame_novedad, width=25, font=("Arial", 12), relief="solid", bd=1)
nov_descripcion.grid(row=6, column=1, sticky="w", pady=10)

# fila7: nov_prioridad
tk.Label(form_frame_novedad, text="Prioridad:", font=("Arial", 12)).grid(row=7, column=0, sticky="w", padx=(0, 10), pady=10)
nov_prioridad = tk.Entry(form_frame_novedad, width=25, font=("Arial", 12), relief="solid", bd=1)
nov_prioridad.grid(row=7, column=1, sticky="w", pady=10)
nov_prioridad.config(validate='key', validatecommand=vcmd_numeric)

# fila8: nov_estado
tk.Label(form_frame_novedad, text="Estado:", font=("Arial", 12)).grid(row=8, column=0, sticky="w", padx=(0, 10), pady=10)
nov_estado = tk.Entry(form_frame_novedad, width=25, font=("Arial", 12), relief="solid", bd=1)
nov_estado.grid(row=8, column=1, sticky="w", pady=10)
nov_estado.config(validate='key', validatecommand=vcmd_numeric)

# fila9: nov_fecha_novedad
tk.Label(form_frame_novedad, text="Fecha Novedad:", font=("Arial", 12)).grid(row=9, column=0, sticky="w", padx=(0, 10), pady=10)
nov_fecha_novedad = DateEntry(form_frame_novedad, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
nov_fecha_novedad.grid(row=9, column=1, sticky="w", pady=10)

# fila10: nov_supervisor_id
tk.Label(form_frame_novedad, text="Supervisor ID:", font=("Arial", 12)).grid(row=10, column=0, sticky="w", padx=(0, 10), pady=10)
nov_supervisor_id = tk.Entry(form_frame_novedad, width=25, font=("Arial", 12), relief="solid", bd=1)
nov_supervisor_id.grid(row=10, column=1, sticky="w", pady=10)
nov_supervisor_id.config(validate='key', validatecommand=vcmd_numeric)

# fila11: nov_fecha_autorizacion
tk.Label(form_frame_novedad, text="Fecha Autorización:", font=("Arial", 12)).grid(row=11, column=0, sticky="w", padx=(0, 10), pady=10)
nov_fecha_autorizacion = DateEntry(form_frame_novedad, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
nov_fecha_autorizacion.grid(row=11, column=1, sticky="w", pady=10)

# fila12: nov_comentarios_supervisor
tk.Label(form_frame_novedad, text="Comentarios Supervisor:", font=("Arial", 12)).grid(row=12, column=0, sticky="w", padx=(0, 10), pady=10)
nov_comentarios_supervisor = tk.Entry(form_frame_novedad, width=25, font=("Arial", 12), relief="solid", bd=1)
nov_comentarios_supervisor.grid(row=12, column=1, sticky="w", pady=10)

# fila13: nov_created_at
tk.Label(form_frame_novedad, text="Created At:", font=("Arial", 12)).grid(row=13, column=0, sticky="w", padx=(0, 10), pady=10)
nov_created_at = DateEntry(form_frame_novedad, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
nov_created_at.grid(row=13, column=1, sticky="w", pady=10)

# fila14: nov_updated_at
tk.Label(form_frame_novedad, text="Updated At:", font=("Arial", 12)).grid(row=14, column=0, sticky="w", padx=(0, 10), pady=10)
nov_updated_at = DateEntry(form_frame_novedad, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
nov_updated_at.grid(row=14, column=1, sticky="w", pady=10)

#FRAME PARA BOTONES DE NOVEDADES
button_frame_novedad = tk.Frame(tab5)
button_frame_novedad.pack(pady=20)

#BOTONES DE ACCCION PARA NOVEDADES
btn_save_novedad = tk.Button(button_frame_novedad, text="Guardar", font=("Arial", 12), bg="blue", fg="white", command=save_novedad)
btn_save_novedad.grid(row=0, column=0, padx=10)

btn_update_novedad = tk.Button(button_frame_novedad, text="Actualizar", font=("Arial", 12), bg="orange", fg="white", command=update_novedad)
btn_update_novedad.grid(row=0, column=1, padx=10)

btn_delete_novedad = tk.Button(button_frame_novedad, text="Eliminar", font=("Arial", 12), bg="red", fg="white", command=delete_novedad)
btn_delete_novedad.grid(row=0, column=2, padx=10)

btn_clear_novedad = tk.Button(button_frame_novedad, text="Limpiar", font=("Arial", 12), bg="gray", fg="white", command=clear_novedad_form)
btn_clear_novedad.grid(row=0, column=3, padx=10)

#FUNCIONES PARA PRODUCTOS
def save_producto():
    messagebox.showinfo("Guardar", "Producto guardado correctamente")
def update_producto():
    messagebox.showinfo("Actualizar", "Producto actualizado correctamente")
def delete_producto():
    if messagebox.askyesno("Eliminar", "¿Está seguro de eliminar este producto?"):
        messagebox.showinfo("Eliminar", "Producto eliminado correctamente")
def clear_producto_form():
    # Limpiar todos los campos de la pestaña Productos
    prod_id.delete(0, tk.END)
    prod_codigo.delete(0, tk.END)
    prod_nombre.delete(0, tk.END)
    prod_descripcion.delete(0, tk.END)
    prod_unidad_medida.delete(0, tk.END)
    prod_precio_unitario.delete(0, tk.END)
    prod_stock_minimo.delete(0, tk.END)
    prod_stock_actual.delete(0, tk.END)
    prod_activo.delete(0, tk.END)
    prod_created_at.delete(0, tk.END)
    prod_updated_at.delete(0, tk.END)

#CONTENIDO DE LA PESTAÑA 6 PRODUCTOS
# TITULO
titulo = tk.Label(tab6,text="PRODUCTOS",font=("Arial", 16, "bold"),fg="green")
titulo.pack(pady=20)

#FRAME PARA CONTENER EL FORMULARIO
form_frame_producto = tk.Frame(tab6)
form_frame_producto.pack(pady=20, anchor="w", padx=50)

# Variables con prefijo 'prod_' para evitar conflictos
# fila1: prod_id
tk.Label(form_frame_producto, text="ID:", font=("Arial", 12)).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
prod_id = tk.Entry(form_frame_producto, width=25, font=("Arial", 12), relief="solid", bd=1)
prod_id.grid(row=1, column=1, sticky="w", pady=10)
prod_id.config(validate='key', validatecommand=vcmd_numeric)

# fila2: prod_codigo
tk.Label(form_frame_producto, text="Código:", font=("Arial", 12)).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
prod_codigo = tk.Entry(form_frame_producto, width=25, font=("Arial", 12), relief="solid", bd=1)
prod_codigo.grid(row=2, column=1, sticky="w", pady=10)
prod_codigo.config(validate='key', validatecommand=vcmd_alphanumeric)

# fila3: prod_nombre
tk.Label(form_frame_producto, text="Nombre:", font=("Arial", 12)).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
prod_nombre = tk.Entry(form_frame_producto, width=25, font=("Arial", 12), relief="solid", bd=1)
prod_nombre.grid(row=3, column=1, sticky="w", pady=10)
prod_nombre.config(validate='key', validatecommand=vcmd_text)

# fila4: prod_descripcion
tk.Label(form_frame_producto, text="Descripción:", font=("Arial", 12)).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
prod_descripcion = tk.Entry(form_frame_producto, width=25, font=("Arial", 12), relief="solid", bd=1)
prod_descripcion.grid(row=4, column=1, sticky="w", pady=10)
prod_descripcion.config(validate='key', validatecommand=vcmd_text)

# fila5: prod_unidad_medida
tk.Label(form_frame_producto, text="Unidad Medida:", font=("Arial", 12)).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
prod_unidad_medida = tk.Entry(form_frame_producto, width=25, font=("Arial", 12), relief="solid", bd=1)
prod_unidad_medida.grid(row=5, column=1, sticky="w", pady=10)
prod_unidad_medida.config(validate='key', validatecommand=vcmd_text)

# fila6: prod_precio_unitario
tk.Label(form_frame_producto, text="Precio Unitario:", font=("Arial", 12)).grid(row=6, column=0, sticky="w", padx=(0, 10), pady=10)
prod_precio_unitario = tk.Entry(form_frame_producto, width=25, font=("Arial", 12), relief="solid", bd=1)
prod_precio_unitario.grid(row=6, column=1, sticky="w", pady=10)
prod_precio_unitario.config(validate='key', validatecommand=vcmd_numeric)

# fila7: prod_stock_minimo
tk.Label(form_frame_producto, text="Stock Mínimo:", font=("Arial", 12)).grid(row=7, column=0, sticky="w", padx=(0, 10), pady=10)
prod_stock_minimo = tk.Entry(form_frame_producto, width=25, font=("Arial", 12), relief="solid", bd=1)
prod_stock_minimo.grid(row=7, column=1, sticky="w", pady=10)
prod_stock_minimo.config(validate='key', validatecommand=vcmd_numeric)

# fila8: prod_stock_actual
tk.Label(form_frame_producto, text="Stock Actual:", font=("Arial", 12)).grid(row=8, column=0, sticky="w", padx=(0, 10), pady=10)
prod_stock_actual = tk.Entry(form_frame_producto, width=25, font=("Arial", 12), relief="solid", bd=1)
prod_stock_actual.grid(row=8, column=1, sticky="w", pady=10)
prod_stock_actual.config(validate='key', validatecommand=vcmd_numeric)

# fila9: prod_activo
tk.Label(form_frame_producto, text="Activo (0/1):", font=("Arial", 12)).grid(row=9, column=0, sticky="w", padx=(0, 10), pady=10)
prod_activo = tk.Entry(form_frame_producto, width=25, font=("Arial", 12), relief="solid", bd=1)
prod_activo.grid(row=9, column=1, sticky="w", pady=10)
prod_activo.config(validate='key', validatecommand=vcmd_numeric)

# fila10: prod_created_at
tk.Label(form_frame_producto, text="Created At:", font=("Arial", 12)).grid(row=10, column=0, sticky="w", padx=(0, 10), pady=10)
prod_created_at = DateEntry(form_frame_producto, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
prod_created_at.grid(row=10, column=1, sticky="w", pady=10)

# fila11: prod_updated_at
tk.Label(form_frame_producto, text="Updated At:", font=("Arial", 12)).grid(row=11, column=0, sticky="w", padx=(0, 10), pady=10)
prod_updated_at = DateEntry(form_frame_producto, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
prod_updated_at.grid(row=11, column=1, sticky="w", pady=10)

#FRAME PARA BOTONES DE PRODUCTOS
button_frame_producto = tk.Frame(tab6)
button_frame_producto.pack(pady=20)

#BOTONES DE ACCCION PARA PRODUCTOS
btn_save_producto = tk.Button(button_frame_producto, text="Guardar", font=("Arial", 12), bg="blue", fg="white", command=save_producto)
btn_save_producto.grid(row=0, column=0, padx=10)

btn_update_producto = tk.Button(button_frame_producto, text="Actualizar", font=("Arial", 12), bg="orange", fg="white", command=update_producto)
btn_update_producto.grid(row=0, column=1, padx=10)

btn_delete_producto = tk.Button(button_frame_producto, text="Eliminar", font=("Arial", 12), bg="red", fg="white", command=delete_producto)
btn_delete_producto.grid(row=0, column=2, padx=10)

btn_clear_producto = tk.Button(button_frame_producto, text="Limpiar", font=("Arial", 12), bg="gray", fg="white", command=clear_producto_form)
btn_clear_producto.grid(row=0, column=3, padx=10)

#FUNCIONES PARA REGISTROS PRODUCCION
def save_registro_produccion():
    messagebox.showinfo("Guardar", "Registro de producción guardado correctamente")
def update_registro_produccion():
    messagebox.showinfo("Actualizar", "Registro de producción actualizado correctamente")
def delete_registro_produccion():
    if messagebox.askyesno("Eliminar", "¿Está seguro de eliminar este registro de producción?"):
        messagebox.showinfo("Eliminar", "Registro de producción eliminado correctamente")
def clear_registro_produccion_form():
    # Limpiar todos los campos de la pestaña Registros Producción
    reg_prod_id.delete(0, tk.END)
    reg_prod_producto_id.delete(0, tk.END)
    reg_prod_usuario_id.delete(0, tk.END)
    reg_prod_turno_id.delete(0, tk.END)
    reg_prod_fecha_produccion.delete(0, tk.END)
    reg_prod_cantidad_producida.delete(0, tk.END)
    reg_prod_cantidad_defectuosa.delete(0, tk.END)
    reg_prod_observaciones.delete(0, tk.END)
    reg_prod_estado.delete(0, tk.END)
    reg_prod_supervisor_id.delete(0, tk.END)
    reg_prod_fecha_validacion.delete(0, tk.END)
    reg_prod_comentarios_supervisor.delete(0, tk.END)
    reg_prod_created_at.delete(0, tk.END)
    reg_prod_updated_at.delete(0, tk.END)

#CONTENIDO DE LA PESTAÑA 7 REGISTROS PRODUCCION
# TITULO
titulo = tk.Label(tab7,text="REGISTROS PRODUCCIÓN",font=("Arial", 16, "bold"),fg="green")
titulo.pack(pady=20)

#FRAME PARA CONTENER EL FORMULARIO
form_frame_registro_produccion = tk.Frame(tab7)
form_frame_registro_produccion.pack(pady=20, anchor="w", padx=50)

# Variables con prefijo 'reg_prod_' para evitar conflictos
# fila1: reg_prod_id
tk.Label(form_frame_registro_produccion, text="ID:", font=("Arial", 12)).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
reg_prod_id = tk.Entry(form_frame_registro_produccion, width=25, font=("Arial", 12), relief="solid", bd=1)
reg_prod_id.grid(row=1, column=1, sticky="w", pady=10)
reg_prod_id.config(validate='key', validatecommand=vcmd_numeric)

# fila2: reg_prod_producto_id
tk.Label(form_frame_registro_produccion, text="Producto ID:", font=("Arial", 12)).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
reg_prod_producto_id = tk.Entry(form_frame_registro_produccion, width=25, font=("Arial", 12), relief="solid", bd=1)
reg_prod_producto_id.grid(row=2, column=1, sticky="w", pady=10)
reg_prod_producto_id.config(validate='key', validatecommand=vcmd_numeric)

# fila3: reg_prod_usuario_id
tk.Label(form_frame_registro_produccion, text="Usuario ID:", font=("Arial", 12)).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
reg_prod_usuario_id = tk.Entry(form_frame_registro_produccion, width=25, font=("Arial", 12), relief="solid", bd=1)
reg_prod_usuario_id.grid(row=3, column=1, sticky="w", pady=10)
reg_prod_usuario_id.config(validate='key', validatecommand=vcmd_numeric)

# fila4: reg_prod_turno_id
tk.Label(form_frame_registro_produccion, text="Turno ID:", font=("Arial", 12)).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
reg_prod_turno_id = tk.Entry(form_frame_registro_produccion, width=25, font=("Arial", 12), relief="solid", bd=1)
reg_prod_turno_id.grid(row=4, column=1, sticky="w", pady=10)
reg_prod_turno_id.config(validate='key', validatecommand=vcmd_numeric)

# fila5: reg_prod_fecha_produccion
tk.Label(form_frame_registro_produccion, text="Fecha Producción:", font=("Arial", 12)).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
reg_prod_fecha_produccion = DateEntry(form_frame_registro_produccion, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
reg_prod_fecha_produccion.grid(row=5, column=1, sticky="w", pady=10)

# fila6: reg_prod_cantidad_producida
tk.Label(form_frame_registro_produccion, text="Cantidad Producida:", font=("Arial", 12)).grid(row=6, column=0, sticky="w", padx=(0, 10), pady=10)
reg_prod_cantidad_producida = tk.Entry(form_frame_registro_produccion, width=25, font=("Arial", 12), relief="solid", bd=1)
reg_prod_cantidad_producida.grid(row=6, column=1, sticky="w", pady=10)
reg_prod_cantidad_producida.config(validate='key', validatecommand=vcmd_numeric)

# fila7: reg_prod_cantidad_defectuosa
tk.Label(form_frame_registro_produccion, text="Cantidad Defectuosa:", font=("Arial", 12)).grid(row=7, column=0, sticky="w", padx=(0, 10), pady=10)
reg_prod_cantidad_defectuosa = tk.Entry(form_frame_registro_produccion, width=25, font=("Arial", 12), relief="solid", bd=1)
reg_prod_cantidad_defectuosa.grid(row=7, column=1, sticky="w", pady=10)
reg_prod_cantidad_defectuosa.config(validate='key', validatecommand=vcmd_numeric)

# fila8: reg_prod_observaciones
tk.Label(form_frame_registro_produccion, text="Observaciones:", font=("Arial", 12)).grid(row=8, column=0, sticky="w", padx=(0, 10), pady=10)
reg_prod_observaciones = tk.Entry(form_frame_registro_produccion, width=25, font=("Arial", 12), relief="solid", bd=1)
reg_prod_observaciones.grid(row=8, column=1, sticky="w", pady=10)
reg_prod_observaciones.config(validate='key', validatecommand=vcmd_text)

# fila9: reg_prod_estado
tk.Label(form_frame_registro_produccion, text="Estado:", font=("Arial", 12)).grid(row=9, column=0, sticky="w", padx=(0, 10), pady=10)
reg_prod_estado = tk.Entry(form_frame_registro_produccion, width=25, font=("Arial", 12), relief="solid", bd=1)
reg_prod_estado.grid(row=9, column=1, sticky="w", pady=10)
reg_prod_estado.config(validate='key', validatecommand=vcmd_numeric)

# fila10: reg_prod_supervisor_id
tk.Label(form_frame_registro_produccion, text="Supervisor ID:", font=("Arial", 12)).grid(row=10, column=0, sticky="w", padx=(0, 10), pady=10)
reg_prod_supervisor_id = tk.Entry(form_frame_registro_produccion, width=25, font=("Arial", 12), relief="solid", bd=1)
reg_prod_supervisor_id.grid(row=10, column=1, sticky="w", pady=10)
reg_prod_supervisor_id.config(validate='key', validatecommand=vcmd_numeric)

# fila11: reg_prod_fecha_validacion
tk.Label(form_frame_registro_produccion, text="Fecha Validación:", font=("Arial", 12)).grid(row=11, column=0, sticky="w", padx=(0, 10), pady=10)
reg_prod_fecha_validacion = DateEntry(form_frame_registro_produccion, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
reg_prod_fecha_validacion.grid(row=11, column=1, sticky="w", pady=10)

# fila12: reg_prod_comentarios_supervisor
tk.Label(form_frame_registro_produccion, text="Comentarios Supervisor:", font=("Arial", 12)).grid(row=12, column=0, sticky="w", padx=(0, 10), pady=10)
reg_prod_comentarios_supervisor = tk.Entry(form_frame_registro_produccion, width=25, font=("Arial", 12), relief="solid", bd=1)
reg_prod_comentarios_supervisor.grid(row=12, column=1, sticky="w", pady=10)
reg_prod_comentarios_supervisor.config(validate='key', validatecommand=vcmd_text)

# fila13: reg_prod_created_at
tk.Label(form_frame_registro_produccion, text="Created At:", font=("Arial", 12)).grid(row=13, column=0, sticky="w", padx=(0, 10), pady=10)
reg_prod_created_at = DateEntry(form_frame_registro_produccion, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
reg_prod_created_at.grid(row=13, column=1, sticky="w", pady=10)

# fila14: reg_prod_updated_at
tk.Label(form_frame_registro_produccion, text="Updated At:", font=("Arial", 12)).grid(row=14, column=0, sticky="w", padx=(0, 10), pady=10)
reg_prod_updated_at = DateEntry(form_frame_registro_produccion, width=22, font=("Arial", 12), background='darkblue',
                                    foreground='white', borderwidth=2)
reg_prod_updated_at.grid(row=14, column=1, sticky="w", pady=10)

#FRAME PARA BOTONES DE REGISTROS PRODUCCION
button_frame_registro_produccion = tk.Frame(tab7)
button_frame_registro_produccion.pack(pady=20)

#BOTONES DE ACCCION PARA REGISTROS PRODUCCION
btn_save_registro_produccion = tk.Button(button_frame_registro_produccion, text="Guardar", font=("Arial", 12), bg="blue", fg="white", command=save_registro_produccion)
btn_save_registro_produccion.grid(row=0, column=0, padx=10)

btn_update_registro_produccion = tk.Button(button_frame_registro_produccion, text="Actualizar", font=("Arial", 12), bg="orange", fg="white", command=update_registro_produccion)
btn_update_registro_produccion.grid(row=0, column=1, padx=10)

btn_delete_registro_produccion = tk.Button(button_frame_registro_produccion, text="Eliminar", font=("Arial", 12), bg="red", fg="white", command=delete_registro_produccion)
btn_delete_registro_produccion.grid(row=0, column=2, padx=10)

btn_clear_registro_produccion = tk.Button(button_frame_registro_produccion, text="Limpiar", font=("Arial", 12), bg="gray", fg="white", command=clear_registro_produccion_form)
btn_clear_registro_produccion.grid(row=0, column=3, padx=10)

#FUNCIONES PARA ROLES
def save_rol():
    messagebox.showinfo("Guardar", "Rol guardado correctamente")
def update_rol():
    messagebox.showinfo("Actualizar", "Rol actualizado correctamente")
def delete_rol():
    if messagebox.askyesno("Eliminar", "¿Está seguro de eliminar este rol?"):
        messagebox.showinfo("Eliminar", "Rol eliminado correctamente")
def clear_rol_form():
    # Limpiar todos los campos de la pestaña Roles
    rol_id.delete(0, tk.END)
    rol_nombre.delete(0, tk.END)
    rol_descripcion.delete(0, tk.END)
    rol_permisos.delete(0, tk.END)
    rol_created_at.delete(0, tk.END)
    rol_updated_at.delete(0, tk.END)



# CONTENIDO DE LA PESTAÑA 8 ROLES
# TITULO
titulo = tk.Label(tab8,text="ROLES",font=("Arial", 16, "bold"),fg="green")
titulo.pack(pady=20)

# FRAME PARA CONTENER EL FORMULARIO
form_frame_rol = tk.Frame(tab8)
form_frame_rol.pack(pady=20, anchor="w", padx=50)

# Variables con prefijo 'rol_' para evitar conflictos
# fila1: rol_id
tk.Label(form_frame_rol, text="ID:", font=("Arial", 12)).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
rol_id = tk.Entry(form_frame_rol, width=25, font=("Arial", 12), relief="solid", bd=1)
rol_id.grid(row=1, column=1, sticky="w", pady=10)
rol_id.config(validate='key', validatecommand=vcmd_numeric)

# fila2: rol_nombre
tk.Label(form_frame_rol, text="Nombre:", font=("Arial", 12)).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
rol_nombre = tk.Entry(form_frame_rol, width=25, font=("Arial", 12), relief="solid", bd=1)
rol_nombre.grid(row=2, column=1, sticky="w", pady=10)
rol_nombre.config(validate='key', validatecommand=vcmd_text)

# fila3: rol_descripcion
tk.Label(form_frame_rol, text="Descripción:", font=("Arial", 12)).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
rol_descripcion = tk.Entry(form_frame_rol, width=25, font=("Arial", 12), relief="solid", bd=1)
rol_descripcion.grid(row=3, column=1, sticky="w", pady=10)
rol_descripcion.config(validate='key', validatecommand=vcmd_text)

# fila4: rol_permisos
tk.Label(form_frame_rol, text="Permisos:", font=("Arial", 12)).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
rol_permisos = tk.Entry(form_frame_rol, width=25, font=("Arial", 12), relief="solid", bd=1)
rol_permisos.grid(row=4, column=1, sticky="w", pady=10)
rol_permisos.config(validate='key', validatecommand=vcmd_text)

# fila5: rol_created_at
tk.Label(form_frame_rol, text="Created At:", font=("Arial", 12)).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
rol_created_at = DateEntry(form_frame_rol, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
rol_created_at.grid(row=5, column=1, sticky="w", pady=10)

# fila6: rol_updated_at
tk.Label(form_frame_rol, text="Updated At:", font=("Arial", 12)).grid(row=6, column=0, sticky="w", padx=(0, 10), pady=10)
rol_updated_at = DateEntry(form_frame_rol, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
rol_updated_at.grid(row=6, column=1, sticky="w", pady=10)

# FRAME PARA BOTONES DE ROLES
button_frame_rol = tk.Frame(tab8)
button_frame_rol.pack(pady=20)

# BOTONES DE ACCCION PARA ROLES
btn_save_rol = tk.Button(button_frame_rol, text="Guardar", font=("Arial", 12), bg="blue", fg="white", command=save_rol)
btn_save_rol.grid(row=0, column=0, padx=10)

btn_update_rol = tk.Button(button_frame_rol, text="Actualizar", font=("Arial", 12), bg="orange", fg="white", command=update_rol)
btn_update_rol.grid(row=0, column=1, padx=10)

btn_delete_rol = tk.Button(button_frame_rol, text="Eliminar", font=("Arial", 12), bg="red", fg="white", command=delete_rol)
btn_delete_rol.grid(row=0, column=2, padx=10)

btn_clear_rol = tk.Button(button_frame_rol, text="Limpiar", font=("Arial", 12), bg="gray", fg="white", command=clear_rol_form)
btn_clear_rol.grid(row=0, column=3, padx=10)

# FUNCIONES PARA TURNOS
def save_turno():
    messagebox.showinfo("Guardar", "Turno guardado correctamente")
def update_turno():
    messagebox.showinfo("Actualizar", "Turno actualizado correctamente")
def delete_turno():
    if messagebox.askyesno("Eliminar", "¿Está seguro de eliminar este turno?"):
        messagebox.showinfo("Eliminar", "Turno eliminado correctamente")
def clear_turno_form():
    # Limpiar todos los campos de la pestaña Turnos
    turno_id.delete(0, tk.END)
    turno_nombre.delete(0, tk.END)
    turno_hora_inicio.delete(0, tk.END)
    turno_hora_fin.delete(0, tk.END)
    turno_descripcion.delete(0, tk.END)
    turno_activo.delete(0, tk.END)
    turno_created_at.delete(0, tk.END)
    turno_updated_at.delete(0, tk.END)

# CONTENIDO DE LA PESTAÑA 9 TURNOS
# TITULO
titulo = tk.Label(tab9,text="TURNOS",font=("Arial", 16, "bold"),fg="green")
titulo.pack(pady=20)

# FRAME PARA CONTENER EL FORMULARIO
form_frame_turno = tk.Frame(tab9)
form_frame_turno.pack(pady=20, anchor="w", padx=50)

# Variables con prefijo 'turno_' para evitar conflictos
# fila1: turno_id
tk.Label(form_frame_turno, text="ID:", font=("Arial", 12)).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
turno_id = tk.Entry(form_frame_turno, width=25, font=("Arial", 12), relief="solid", bd=1)
turno_id.grid(row=1, column=1, sticky="w", pady=10)
turno_id.config(validate='key', validatecommand=vcmd_numeric)

# fila2: turno_nombre
tk.Label(form_frame_turno, text="Nombre:", font=("Arial", 12)).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
turno_nombre = tk.Entry(form_frame_turno, width=25, font=("Arial", 12), relief="solid", bd=1)
turno_nombre.grid(row=2, column=1, sticky="w", pady=10)
turno_nombre.config(validate='key', validatecommand=vcmd_text)

# fila3: turno_hora_inicio
tk.Label(form_frame_turno, text="Hora Inicio (HH:MM):", font=("Arial", 12)).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
turno_hora_inicio = tk.Entry(form_frame_turno, width=25, font=("Arial", 12), relief="solid", bd=1)
turno_hora_inicio.grid(row=3, column=1, sticky="w", pady=10)
turno_hora_inicio.config(validate='key', validatecommand=vcmd_time)

# fila4: turno_hora_fin
tk.Label(form_frame_turno, text="Hora Fin (HH:MM):", font=("Arial", 12)).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
turno_hora_fin = tk.Entry(form_frame_turno, width=25, font=("Arial", 12), relief="solid", bd=1)
turno_hora_fin.grid(row=4, column=1, sticky="w", pady=10)
turno_hora_fin.config(validate='key', validatecommand=vcmd_time)

# fila5: turno_descripcion
tk.Label(form_frame_turno, text="Descripción:", font=("Arial", 12)).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
turno_descripcion = tk.Entry(form_frame_turno, width=25, font=("Arial", 12), relief="solid", bd=1)
turno_descripcion.grid(row=5, column=1, sticky="w", pady=10)
turno_descripcion.config(validate='key', validatecommand=vcmd_text)

# fila6: turno_activo
tk.Label(form_frame_turno, text="Activo (0/1):", font=("Arial", 12)).grid(row=6, column=0, sticky="w", padx=(0, 10), pady=10)
turno_activo = tk.Entry(form_frame_turno, width=25, font=("Arial", 12), relief="solid", bd=1)
turno_activo.grid(row=6, column=1, sticky="w", pady=10)
turno_activo.config(validate='key', validatecommand=vcmd_numeric)

# fila7: turno_created_at
tk.Label(form_frame_turno, text="Created At:", font=("Arial", 12)).grid(row=7, column=0, sticky="w", padx=(0, 10), pady=10)
turno_created_at = DateEntry(form_frame_turno, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
turno_created_at.grid(row=7, column=1, sticky="w", pady=10)

# fila8: turno_updated_at
tk.Label(form_frame_turno, text="Updated At:", font=("Arial", 12)).grid(row=8, column=0, sticky="w", padx=(0, 10), pady=10)
turno_updated_at = DateEntry(form_frame_turno, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
turno_updated_at.grid(row=8, column=1, sticky="w", pady=10)

# FRAME PARA BOTONES DE TURNOS
button_frame_turno = tk.Frame(tab9)
button_frame_turno.pack(pady=20)

# BOTONES DE ACCCION PARA TURNOS
btn_save_turno = tk.Button(button_frame_turno, text="Guardar", font=("Arial", 12), bg="blue", fg="white", command=save_turno)
btn_save_turno.grid(row=0, column=0, padx=10)

btn_update_turno = tk.Button(button_frame_turno, text="Actualizar", font=("Arial", 12), bg="orange", fg="white", command=update_turno)
btn_update_turno.grid(row=0, column=1, padx=10)

btn_delete_turno = tk.Button(button_frame_turno, text="Eliminar", font=("Arial", 12), bg="red", fg="white", command=delete_turno)
btn_delete_turno.grid(row=0, column=2, padx=10)

btn_clear_turno = tk.Button(button_frame_turno, text="Limpiar", font=("Arial", 12), bg="gray", fg="white", command=clear_turno_form)
btn_clear_turno.grid(row=0, column=3, padx=10)

#FUNCIONES PARA USUARIOS
def save_usuario():
    messagebox.showinfo("Guardar", "Usuario guardado correctamente")
def update_usuario():
    messagebox.showinfo("Actualizar", "Usuario actualizado correctamente")
def delete_usuario():
    if messagebox.askyesno("Eliminar", "¿Está seguro de eliminar este usuario?"):
        messagebox.showinfo("Eliminar", "Usuario eliminado correctamente")
def clear_usuario_form():
    # Limpiar todos los campos de la pestaña Usuarios
    user_id.delete(0, tk.END)
    user_username.delete(0, tk.END)
    user_email.delete(0, tk.END)
    user_password_hash.delete(0, tk.END)
    user_nombre.delete(0, tk.END)
    user_apellido.delete(0, tk.END)
    user_telefono.delete(0, tk.END)
    user_rol_id.delete(0, tk.END)
    user_activo.delete(0, tk.END)
    user_ultimo_acceso.delete(0, tk.END)
    user_created_at.delete(0, tk.END)
    user_updated_at.delete(0, tk.END)

# CONTENIDO DE LA PESTAÑA 10 USUARIOS
# TITULO
titulo = tk.Label(tab10,text="USUARIOS",font=("Arial", 16, "bold"),fg="green")
titulo.pack(pady=20)

# FRAME PARA CONTENER EL FORMULARIO
form_frame_usuario = tk.Frame(tab10)
form_frame_usuario.pack(pady=20, anchor="w", padx=50)

# Variables con prefijo 'user_' para evitar conflictos
# fila1: user_id
tk.Label(form_frame_usuario, text="ID:", font=("Arial", 12)).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
user_id = tk.Entry(form_frame_usuario, width=25, font=("Arial", 12), relief="solid", bd=1)
user_id.grid(row=1, column=1, sticky="w", pady=10)
user_id.config(validate='key', validatecommand=vcmd_numeric)

# fila2: user_username
tk.Label(form_frame_usuario, text="Username:", font=("Arial", 12)).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
user_username = tk.Entry(form_frame_usuario, width=25, font=("Arial", 12), relief="solid", bd=1)
user_username.grid(row=2, column=1, sticky="w", pady=10)
user_username.config(validate='key', validatecommand=vcmd_alphanumeric)

# fila3: user_email
tk.Label(form_frame_usuario, text="Email:", font=("Arial", 12)).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
user_email = tk.Entry(form_frame_usuario, width=25, font=("Arial", 12), relief="solid", bd=1)
user_email.grid(row=3, column=1, sticky="w", pady=10)
user_email.config(validate='key', validatecommand=vcmd_email)

# fila4: user_password_hash
tk.Label(form_frame_usuario, text="Password Hash:", font=("Arial", 12)).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
user_password_hash = tk.Entry(form_frame_usuario, width=25, font=("Arial", 12), relief="solid", bd=1, show="*")
user_password_hash.grid(row=4, column=1, sticky="w", pady=10)
user_password_hash.config(validate='key', validatecommand=vcmd_alphanumeric)

# fila5: user_nombre
tk.Label(form_frame_usuario, text="Nombre:", font=("Arial", 12)).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
user_nombre = tk.Entry(form_frame_usuario, width=25, font=("Arial", 12), relief="solid", bd=1)
user_nombre.grid(row=5, column=1, sticky="w", pady=10)
user_nombre.config(validate='key', validatecommand=vcmd_text)

# fila6: user_apellido
tk.Label(form_frame_usuario, text="Apellido:", font=("Arial", 12)).grid(row=6, column=0, sticky="w", padx=(0, 10), pady=10)
user_apellido = tk.Entry(form_frame_usuario, width=25, font=("Arial", 12), relief="solid", bd=1)
user_apellido.grid(row=6, column=1, sticky="w", pady=10)
user_apellido.config(validate='key', validatecommand=vcmd_text)

# fila7: user_telefono
tk.Label(form_frame_usuario, text="Teléfono:", font=("Arial", 12)).grid(row=7, column=0, sticky="w", padx=(0, 10), pady=10)
user_telefono = tk.Entry(form_frame_usuario, width=25, font=("Arial", 12), relief="solid", bd=1)
user_telefono.grid(row=7, column=1, sticky="w", pady=10)
user_telefono.config(validate='key', validatecommand=vcmd_phone)

# fila8: user_rol_id
tk.Label(form_frame_usuario, text="Rol ID:", font=("Arial", 12)).grid(row=8, column=0, sticky="w", padx=(0, 10), pady=10)
user_rol_id = tk.Entry(form_frame_usuario, width=25, font=("Arial", 12), relief="solid", bd=1)
user_rol_id.grid(row=8, column=1, sticky="w", pady=10)
user_rol_id.config(validate='key', validatecommand=vcmd_numeric)

# fila9: user_activo
tk.Label(form_frame_usuario, text="Activo (0/1):", font=("Arial", 12)).grid(row=9, column=0, sticky="w", padx=(0, 10), pady=10)
user_activo = tk.Entry(form_frame_usuario, width=25, font=("Arial", 12), relief="solid", bd=1)
user_activo.grid(row=9, column=1, sticky="w", pady=10)
user_activo.config(validate='key', validatecommand=vcmd_numeric)

# fila10: user_ultimo_acceso
tk.Label(form_frame_usuario, text="Último Acceso:", font=("Arial", 12)).grid(row=10, column=0, sticky="w", padx=(0, 10), pady=10)
user_ultimo_acceso = DateEntry(form_frame_usuario, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
user_ultimo_acceso.grid(row=10, column=1, sticky="w", pady=10)

# fila11: user_created_at
tk.Label(form_frame_usuario, text="Created At:", font=("Arial", 12)).grid(row=11, column=0, sticky="w", padx=(0, 10), pady=10)
user_created_at = DateEntry(form_frame_usuario, width=22, font=("Arial", 12), background='darkblue',
                                    foreground='white', borderwidth=2)
user_created_at.grid(row=11, column=1, sticky="w", pady=10)

# fila12: user_updated_at
tk.Label(form_frame_usuario, text="Updated At:", font=("Arial", 12)).grid(row=12, column=0, sticky="w", padx=(0, 10), pady=10)
user_updated_at = DateEntry(form_frame_usuario, width=22, font=("Arial", 12), background='darkblue',
                                  foreground='white', borderwidth=2)
user_updated_at.grid(row=12, column=1, sticky="w", pady=10)

# FRAME PARA BOTONES DE USUARIOS
button_frame_usuario = tk.Frame(tab10)
button_frame_usuario.pack(pady=20)

# BOTONES DE ACCCION PARA USUARIOS
btn_save_usuario = tk.Button(button_frame_usuario, text="Guardar", font=("Arial", 12), bg="blue", fg="white", command=save_usuario)
btn_save_usuario.grid(row=0, column=0, padx=10)

btn_update_usuario = tk.Button(button_frame_usuario, text="Actualizar", font=("Arial", 12), bg="orange", fg="white", command=update_usuario)
btn_update_usuario.grid(row=0, column=1, padx=10)

btn_delete_usuario = tk.Button(button_frame_usuario, text="Eliminar", font=("Arial", 12), bg="red", fg="white", command=delete_usuario)
btn_delete_usuario.grid(row=0, column=2, padx=10)

btn_clear_usuario = tk.Button(button_frame_usuario, text="Limpiar", font=("Arial", 12), bg="gray", fg="white", command=clear_usuario_form)
btn_clear_usuario.grid(row=0, column=3, padx=10)















































































































































































































































































































































































































































root.mainloop()






































































































































































































































































































































































































