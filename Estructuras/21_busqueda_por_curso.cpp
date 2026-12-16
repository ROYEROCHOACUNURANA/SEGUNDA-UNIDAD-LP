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
    string curso;
    getline(cin >> ws, curso);
    for (int i=0; i<5; i++) {
        if (a[i].curso != curso) continue;
        cout << a[i].nombres << " " << a[i].paterno
             << " " << a[i].materno << " " << a[i].codigo
             << " " << a[i].ciclo << " " << a[i].curso
             << " " << a[i].nota << endl;
    }
    return 0;
}
