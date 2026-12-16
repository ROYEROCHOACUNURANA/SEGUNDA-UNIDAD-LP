#include <iostream>
#include <string>
using namespace std;
struct Estudiante {
    string nombres, paterno, materno;
    int codigo;
    string ciclo, curso;
    float nota;
};
int main() {
    Estudiante a[5];
    for (int i=0; i<5; i++) {
        getline(cin >> ws, a[i].nombres);
        getline(cin >> ws, a[i].paterno);
        getline(cin >> ws, a[i].materno);
        cin >> a[i].codigo >> a[i].ciclo;
        getline(cin >> ws, a[i].curso);
        cin >> a[i].nota;
    }
    float mayor = a[0].nota;
    for (int i=1; i<5; i++)
        if (a[i].nota > mayor) mayor = a[i].nota;
    for (int i=0; i<5; i++) {
        if (a[i].nota != mayor) continue;
        cout << a[i].nombres << " " << a[i].paterno
             << " " << a[i].materno << " " << a[i].codigo
             << " " << a[i].ciclo << " " << a[i].curso
             << " " << a[i].nota << endl;
    }
    return 0;
}
