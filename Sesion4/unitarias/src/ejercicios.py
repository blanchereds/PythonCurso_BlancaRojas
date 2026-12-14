class Calculadora:
    def sumar(self, a: float, b: float):
        return a + b

    def multiplicar(self, a: float, b: float):
        return a * b
    
    def dividir(self, a:float, b: float):
        if b == 0:
            raise ValueError("No es posible la division entre cero")
        return a / b