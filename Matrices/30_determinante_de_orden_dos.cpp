#include <iostream>
using namespace std;
int main() {
    int A[2][2];
    for (int i=0; i<2; i++)
        for (int j=0; j<2; j++)
            cin >> A[i][j];
    int d=A[0][0]*A[1][1]-A[0][1]*A[1][0];
    cout << d;
    return 0;
}
