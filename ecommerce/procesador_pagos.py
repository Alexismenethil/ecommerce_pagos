class ResultadoPago:
    def __init__(self, aprobado: bool, codigo: str, monto: float):
        self.aprobado = aprobado
        self.codigo = codigo
        self.monto = monto


class ProcesadorPagos:
    MONTO_MINIMO = 1.0
    LIMITE_DIARIO = 10000.0

    def __init__(self, pasarela, repositorio):
        self.pasarela = pasarela
        self.repositorio = repositorio

    def procesar(self, monto: float, metodo: str, usuario_id: int) -> ResultadoPago:
        if monto < self.MONTO_MINIMO:
            return ResultadoPago(False, 'MONTO_INVALIDO', monto)

        total_dia = self.repositorio.obtener_total_dia(usuario_id)
        if total_dia + monto > self.LIMITE_DIARIO:
            return ResultadoPago(False, 'LIMITE_DIARIO_EXCEDIDO', monto)

        resultado = self.pasarela.cobrar(monto, metodo)
        if resultado.aprobado:
            self.repositorio.registrar_transaccion(usuario_id, monto)
        return resultado
