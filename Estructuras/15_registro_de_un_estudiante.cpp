#include <iostream>
#include <string>
using namespace std;
struct estudiante
    {
        string nombre;
        char  genero;
        int   edad;
        string curso;
        float nota;
    } ;
int main() {
    estudiante grupoa;
    grupoa.nombre = "Carlos";
    grupoa.genero = 'M';
    grupoa.edad = 17;
    grupoa.curso = "Pensamiento computacional";
    grupoa.nota = 4.5;
    cout << "El nombre es:  " << grupoa.nombre  << endl;
    cout << "El estudiante es: " <<grupoa.genero << endl;
    cout << "La edad es:  " << grupoa.edad  << endl;
    cout << "El curso es:  " << grupoa.curso  << endl;
    cout << "La nota es: " << grupoa.nota;
    return 0;
}
