from usuario import Usuario
class Cliente(Usuario):
    def __init__(self, noombre: str, correo: str, saldo: float):
        super().__init__(noombre, correo)
        self.saldo = saldo

    def mostrar_info(self) -> str:
        return f"cliente: {self.nombre}, correo: {self.correo}, saldo: ${self.saldo:.2f}"