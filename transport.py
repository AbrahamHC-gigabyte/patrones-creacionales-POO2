class Transporte:
    def entregar(self) -> str:  # Método que todas las subclases deben implementar
        pass

class Camion(Transporte):
    def entregar(self) -> str:
        return "Entrega por carretera"

class Barco(Transporte):
    def entregar(self) -> str:
        return "Entrega por mar"

class Avion(Transporte):
    def entregar(self) -> str:
        return "Entrega por aire"

class Factory:
    @staticmethod
    def get_transporte(tipo: str) -> Transporte:
        catalogo = {          # Diccionario que asocia un nombre con su clase concreta
            "camion": Camion,
            "barco":  Barco,
            "avion":  Avion,
        }
        if tipo not in catalogo:
            raise ValueError(f"Tipo de transporte desconocido: {tipo}")
        return catalogo[tipo]()  # Instancia y retorna el objeto según el tipo pedido

# El cliente solo llama a Factory; no sabe ni le importa qué clase se crea internamente
t1 = Factory.get_transporte("barco")
print(t1.entregar())   # Entrega por mar

t2 = Factory.get_transporte("avion")
print(t2.entregar())   # Entrega por aire
