#include <iostream>
#include <string>
using namespace std;
struct Libro {
    string titulo;
    string autor;
    int anoPublicacion;
    float precio;
};
int main() {
    Libro libro1;
    libro1.titulo = "Cien años de soledad";
    libro1.autor = "Gabriel García Márquez";
    libro1.anoPublicacion = 1967;
    libro1.precio = 25.50;
    cout << "--- Datos del Libro 1 ---" << endl;
    cout << "Título: " << libro1.titulo << endl;
    cout << "Autor: " << libro1.autor << endl;
    cout << "Año de Publicación: " << libro1.anoPublicacion<<endl;
    cout << "Precio: $" << libro1.precio <<endl;
    cout << endl;
    return 0;
}
