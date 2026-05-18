from unittest.mock import MagicMock
from ecommerce.procesador_pagos import ProcesadorPagos, ResultadoPago


def _hacer_procesador(total_dia=0.0):
    pasarela_mock = MagicMock()
    repo_mock = MagicMock()
    repo_mock.obtener_total_dia.return_value = total_dia
    return ProcesadorPagos(pasarela_mock, repo_mock), pasarela_mock, repo_mock


class TestProcesadorPagos:

    def test_pago_exitoso_registra_transaccion(self):
        # Arrange
        procesador, pasarela, repo = _hacer_procesador(total_dia=0.0)
        pasarela.cobrar.return_value = ResultadoPago(True, 'APROBADO', 150.0)

        # Act
        resultado = procesador.procesar(150.0, 'VISA', usuario_id=42)

        # Assert
        assert resultado.aprobado is True
        repo.registrar_transaccion.assert_called_once_with(42, 150.0)

    def test_monto_menor_al_minimo_rechaza_sin_llamar_pasarela(self):
        # Arrange
        procesador, pasarela, _ = _hacer_procesador()

        # Act
        resultado = procesador.procesar(0.5, 'VISA', usuario_id=1)

        # Assert
        assert resultado.aprobado is False
        assert resultado.codigo == 'MONTO_INVALIDO'
        pasarela.cobrar.assert_not_called()

    def test_exceder_limite_diario_rechaza_pago(self):
        # Arrange
        procesador, pasarela, _ = _hacer_procesador(total_dia=9800.0)

        # Act
        resultado = procesador.procesar(500.0, 'MASTERCARD', usuario_id=7)

        # Assert
        assert resultado.aprobado is False
        assert resultado.codigo == 'LIMITE_DIARIO_EXCEDIDO'
        pasarela.cobrar.assert_not_called()

    def test_pago_rechazado_no_registra_transaccion(self):
        # Arrange
        procesador, pasarela, repo = _hacer_procesador()
        pasarela.cobrar.return_value = ResultadoPago(False, 'FONDOS_INSUFICIENTES', 300.0)

        # Act
        resultado = procesador.procesar(300.0, 'VISA', usuario_id=5)

        # Assert
        assert resultado.aprobado is False
        repo.registrar_transaccion.assert_not_called()
