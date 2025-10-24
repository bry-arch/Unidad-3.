import tkinter as tk
from tkinter import messagebox
from cliente import Cliente
from producto import Producto
from venta import Venta
from tienda import Tienda

# Crear tienda
tienda = Tienda("TechStore")

def registrar_venta():
    nombre = entry_nombre.get()
    correo = entry_correo.get()
    saldo = float(entry_saldo.get())
    cliente = Cliente(nombre, correo, saldo)

    p1 = Producto(entry_producto.get(), float(entry_precio.get()))
    venta = Venta(cliente)
    venta.agregar_producto(p1)
    tienda.registrar_venta(venta)

    messagebox.showinfo("Venta registrada", f"Venta total: ${venta.total():.2f}")

# Ventana principal
ventana = tk.Tk()
ventana.title("Sistema de Ventas - TechStore")

tk.Label(ventana, text="Nombre del cliente:").grid(row=0, column=0)
entry_nombre = tk.Entry(ventana)
entry_nombre.grid(row=0, column=1)

tk.Label(ventana, text="Correo:").grid(row=1, column=0)
entry_correo = tk.Entry(ventana)
entry_correo.grid(row=1, column=1)

tk.Label(ventana, text="Saldo inicial:").grid(row=2, column=0)
entry_saldo = tk.Entry(ventana)
entry_saldo.grid(row=2, column=1)

tk.Label(ventana, text="Producto:").grid(row=3, column=0)
entry_producto = tk.Entry(ventana)
entry_producto.grid(row=3, column=1)

tk.Label(ventana, text="Precio:").grid(row=4, column=0)
entry_precio = tk.Entry(ventana)
entry_precio.grid(row=4, column=1)

tk.Button(ventana, text="Registrar venta", command=registrar_venta).grid(row=5, column=0, columnspan=2)

ventana.mainloop()
