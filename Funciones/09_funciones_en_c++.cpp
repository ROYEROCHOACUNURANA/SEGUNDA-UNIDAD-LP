#include <iostream>
using namespace std;
double doble(double num) {
    return num * 2;
}
int main() {
    double numero;
    cin >> numero;
    cout << "El doble de " << numero
         << " es " << doble(numero);
    return 0;
}
