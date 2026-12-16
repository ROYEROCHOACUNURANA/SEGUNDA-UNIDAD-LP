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
    for (int i=0; i<5; i++) {
        cout << d[i].codigo << " " << d[i].positivos
             << " " << d[i].hospitalizados
             << " " << d[i].camasUCI
             << " " << d[i].defunciones << endl;
    }
    return 0;
}
