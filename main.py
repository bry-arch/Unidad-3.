from cliente import Cliente
from producto import Producto
from venta import Venta
from tienda import Tienda

#crear cliente
cliente1 = Cliente("Luis", "luis@mail.com", 1000)


#crear productos
p1 = Producto("Teclado", 250)
p2 = Producto("Mouse", 150)

#crear venta y agregar productos
venta1 = Venta(cliente1)
venta1.agregar_producto(p1)
venta1.agregar_producto(p2)

#crear venta y registrar venta
tienda = Tienda("TechStore")
tienda.registrar_venta(venta1)

#mostrar resultado
print(cliente1.mostrar_info())
print(f"Total de la venta: ${venta1.total():.2f}")
print(f"Ventas registradas: {len(tienda.ventas)}")

