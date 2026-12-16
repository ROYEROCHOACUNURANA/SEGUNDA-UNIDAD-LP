#include <iostream>
using namespace std;
int main() {
    int A[4];
    for (int i=0; i<4; i++)
        cin >> A[i];
    int aux = A[0];
    for (int i=0; i<3; i++)
        A[i] = A[i+1];
    A[3] = aux;
    for (int i=0; i<4; i++)
        cout << A[i] << " ";
    return 0;
}
