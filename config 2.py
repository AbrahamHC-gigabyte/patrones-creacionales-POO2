class Config:
    _instance = None  # Guarda la única instancia; None significa que aún no se ha creado

    def __new__(cls):
        if cls._instance is None:  # Si no existe instancia, la crea; si ya existe, la reutiliza
            cls._instance = super().__new__(cls)
            cls._instance.db_host = "localhost"
            cls._instance.db_port = 5432
            cls._instance.debug   = True
        return cls._instance

    def show(self):
        print(f"DB: {self.db_host}:{self.db_port}, debug={self.debug}")

# Prueba: ambas variables referencian el mismo objeto
c1 = Config()
c2 = Config()

print(c1 is c2)          # True
print(id(c1) == id(c2))  # True -> misma dirección de memoria, confirma que es una sola instancia
c1.show()                # DB: localhost:5432, debug=True
