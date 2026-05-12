#include <iostream>
using namespace std;

class Config {
private:
    static Config* instance; // Puntero estático: guarda la única instancia de la clase
    Config() {}              // Constructor privado: impide crear objetos con "new Config()" desde afuera

public:
    static Config* getInstance() {
        if (!instance)           // Si no existe instancia, la crea; si ya existe, la reutiliza
            instance = new Config();
        return instance;
    }

    void showMessage() {
        cout << "Configuracion global cargada.\n";
    }
};

Config* Config::instance = nullptr; // Se inicializa en null porque aún no se ha creado ninguna instancia

int main() {
    Config* obj1 = Config::getInstance();
    Config* obj2 = Config::getInstance();

    obj1->showMessage();
    cout << "Son iguales? " << (obj1 == obj2) << endl; // Imprime 1 (true): ambos apuntan al mismo objeto en memoria
    return 0;
}
