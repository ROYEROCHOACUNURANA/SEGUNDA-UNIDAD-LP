#include <iostream>
#include <string>
using namespace std;
struct postulante {
    string nombres, escuela, dni;
    int edad;
};
int main() {
    postulante datos;
    datos.nombres = "Juan";
    datos.escuela = "Inteligencia Artificial";
    datos.dni = "02441644";
    datos.edad = 18;
    cout << datos.nombres << endl;
    cout << datos.escuela << endl;
    cout << datos.dni << endl;
    cout << datos.edad << endl;
    return 0;
}
