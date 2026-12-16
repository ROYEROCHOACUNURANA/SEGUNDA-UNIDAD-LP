#include <iostream>
#include <string>
using namespace std;
struct postulante {
    string nombres, escuela, dni;
    int edad;
};
int main() {
    postulante datos[2];
    for (int i=0; i<2; i++) {
        cin >> datos[i].nombres; cout << endl;
        cin >> datos[i].escuela; cout << endl;
        cin >> datos[i].dni; cout << endl;
        cin >> datos[i].edad; cout << endl;
    }
    for (int i=0; i<2; i++) {
        cout << datos[i].nombres << endl;
        cout << datos[i].escuela << endl;
        cout << datos[i].dni << endl;
        cout << datos[i].edad << endl;
    }
    return 0;
}
