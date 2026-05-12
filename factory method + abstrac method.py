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



class TransporteFactory:
    def crear_vehiculo(self) -> Transporte: pass  # Cada subclase decide qué vehículo crear
    def crear_ruta(self) -> str: pass             # Cada subclase decide qué ruta asignar

class FactoryTerrestre(TransporteFactory):  # Familia terrestre: siempre crea Camion + Autopista
    def crear_vehiculo(self): return Camion()
    def crear_ruta(self):     return "Autopista"

class FactoryMaritima(TransporteFactory):   # Familia marítima: siempre crea Barco + Ruta oceánica
    def crear_vehiculo(self): return Barco()
    def crear_ruta(self):     return "Ruta oceanica"

class FactoryAerea(TransporteFactory):      # Familia aérea: siempre crea Avion + Corredor aéreo
    def crear_vehiculo(self): return Avion()
    def crear_ruta(self):     return "Corredor aereo"

def planificar_entrega(factory: TransporteFactory):
    vehiculo = factory.crear_vehiculo()  # No sabe si es Camion, Barco o Avion; no le importa
    ruta     = factory.crear_ruta()
    return f"{vehiculo.entregar()} | Ruta: {ruta}"
# Se cambia toda la familia de objetos solo cambiando el factory que se pasa
print(planificar_entrega(FactoryTerrestre()))  # Entrega por carretera | Ruta: Autopista
print(planificar_entrega(FactoryAerea()))      # Entrega por aire | Ruta: Corredor aereo

