#include <iostream>
using namespace std;
int main() {
    int A[4];
    for (int i=0; i<4; i++)
        cin >> A[i];
    for (int i=0; i<3; i++)
        for (int j=0; j<3-i; j++)
            if (A[j]>A[j+1]) {
                int aux=A[j];
                A[j]=A[j+1];
                A[j+1]=aux;
            }
    for (int i=0; i<4; i++)
        cout << A[i] << " ";
    return 0;
}
