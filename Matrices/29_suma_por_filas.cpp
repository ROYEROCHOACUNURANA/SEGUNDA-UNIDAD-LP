#include <iostream>
using namespace std;
int main() {
    int A[2][2];
    for (int i=0; i<2; i++)
        for (int j=0; j<2; j++)
            cin >> A[i][j];
    for (int i=0; i<2; i++) {
        int suma=0;
        for (int j=0; j<2; j++)
            suma+=A[i][j];
        cout << suma << endl;
    }
    return 0;
}
