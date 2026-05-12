class Combo:
    def __init__(self):
        self.hamburguesa = None  # Atributos en None porque el combo empieza vacío
        self.bebida      = None
        self.papas       = None

    def __str__(self):  # Define cómo se imprime el combo cuando se hace print()
        return (
            f"=== COMBO ===\n"
            f"  Hamburguesa : {self.hamburguesa}\n"
            f"  Bebida      : {self.bebida}\n"
            f"  Papas       : {self.papas}"
        )


class ComboBuilder:

    def __init__(self):
        self._combo = Combo()  # Crea un combo vacío que se irá llenando paso a paso

    def add_hamburguesa(self, tipo: str):
        self._combo.hamburguesa = tipo
        return self  # Retorna self para poder encadenar el siguiente método

    def add_bebida(self, bebida: str):
        self._combo.bebida = bebida
        return self  # Retorna self para poder encadenar el siguiente método

    def add_papas(self, papas: str):
        self._combo.papas = papas
        return self  # Retorna self para poder encadenar el siguiente método

    def build(self) -> Combo:
        return self._combo  # Entrega el combo ya completo con todos sus componentes


class Director:
    # El Director conoce las recetas; el cliente solo llama combo_clasico() o combo_premium()
    @staticmethod
    def combo_clasico() -> Combo:
        return (ComboBuilder()
                .add_hamburguesa("Classic Burger")
                .add_bebida("Coca-Cola")
                .add_papas("Papas medianas")
                .build())

    @staticmethod
    def combo_premium() -> Combo:
        return (ComboBuilder()
                .add_hamburguesa("Double Cheese")
                .add_bebida("Milkshake")
                .add_papas("Papas grandes")
                .build())


# Uso 1: el cliente arma su combo eligiendo cada componente manualmente
mi_combo = (ComboBuilder()
            .add_hamburguesa("BBQ Bacon")
            .add_bebida("Limonada")
            .add_papas("Papas grandes")
            .build())
print(mi_combo)

# Uso 2: el Director ya tiene el combo armado, solo se llama y se imprime
print(Director.combo_clasico())
