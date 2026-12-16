#include <iostream>
using namespace std;
struct DatosCovid {
    int codigo, positivos, hospitalizados;
    int camasUCI, defunciones;
};
int main() {
    DatosCovid d[5];
    for (int i=0; i<5; i++) {
        cin >> d[i].codigo >> d[i].positivos
            >> d[i].hospitalizados >> d[i].camasUCI
            >> d[i].defunciones;
    }
    int maximo = d[0].defunciones;
    for (int i=1; i<5; i++) {
        if (d[i].defunciones > maximo)
            maximo = d[i].defunciones;
    }
    for (int i=0; i<5; i++) {
        if (d[i].defunciones == maximo)
            cout << d[i].codigo << " " << maximo << endl;
    }
    return 0;
}
