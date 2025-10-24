from usuario import Usuario

class administrador(Usuario):
    def __init__(self, nombre: str, correo: str, permiso: list [str]):
        super().__init__(nombre, correo)
        self.permiso = permiso

    def mostrar_info(self) -> str:
        return f"Administrador: {self.nombre}, correo:¨{self. correo}, permiso:{(self. permiso)}"
