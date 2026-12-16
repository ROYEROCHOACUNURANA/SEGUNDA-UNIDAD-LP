#include <iostream>
using namespace std;
int main() {
    int A[4];
    for (int i=0; i<4; i++)
        cin >> A[i];
    int suma = 0;
    for (int i=0; i<4; i++)
        suma += A[i];
    cout << suma << endl;
    cout << suma / 4.0;
    return 0;
}
