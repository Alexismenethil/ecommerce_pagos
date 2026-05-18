import pytest
from ecommerce.descuentos import AplicadorDescuentos


@pytest.fixture
def aplicador():
    return AplicadorDescuentos()


class TestAplicadorDescuentos:

    def test_cupon_verano_aplica_10_porciento(self, aplicador):
        resultado = aplicador.aplicar_cupon(100.0, 'VERANO10')
        assert resultado == 90.0

    def test_cupon_cyber_aplica_20_porciento(self, aplicador):
        resultado = aplicador.aplicar_cupon(200.0, 'CYBER20')
        assert resultado == 160.0

    def test_cupon_invalido_no_aplica_descuento(self, aplicador):
        resultado = aplicador.aplicar_cupon(100.0, 'INVALIDO')
        assert resultado == 100.0

    def test_cupon_case_insensitive(self, aplicador):
        resultado = aplicador.aplicar_cupon(100.0, 'verano10')
        assert resultado == 90.0

    def test_precio_cero_lanza_excepcion(self, aplicador):
        with pytest.raises(ValueError):
            aplicador.aplicar_cupon(0, 'VERANO10')

    def test_descuento_volumen_menor_10_sin_descuento(self, aplicador):
        resultado = aplicador.aplicar_descuento_volumen(50.0, 5)
        assert resultado == 250.0

    def test_descuento_volumen_mayor_igual_10_aplica_15pct(self, aplicador):
        resultado = aplicador.aplicar_descuento_volumen(50.0, 10)
        assert resultado == 425.0
