class AplicadorDescuentos:
    CUPONES = {
        'VERANO10': 0.10,
        'CYBER20': 0.20,
        'PROMO50': 0.50,
    }

    def aplicar_cupon(self, precio: float, codigo_cupon: str) -> float:
        if precio <= 0:
            raise ValueError('El precio debe ser mayor a cero')
        descuento = self.CUPONES.get(codigo_cupon.upper(), 0.0)
        return round(precio * (1 - descuento), 2)

    def aplicar_descuento_volumen(self, precio_unitario: float, cantidad: int) -> float:
        if cantidad >= 10:
            return round(precio_unitario * cantidad * 0.85, 2)
        return round(precio_unitario * cantidad, 2)
