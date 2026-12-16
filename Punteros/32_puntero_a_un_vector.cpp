#include <iostream>
using namespace std;
int main() {
    int A[4];
    for (int i=0; i<4; i++)
        cin >> A[i];
    int *p=A;
    int suma=0;
    for (int i=0; i<4; i++)
        suma+=*(p+i);
    cout << suma;
    return 0;
}
