#include <iostream>
using namespace std;
int main() {
    int A[2][2];
    for (int i=0; i<2; i++)
        for (int j=0; j<2; j++)
            cin >> A[i][j];
    int p=0, s=0;
    for (int i=0; i<2; i++) {
        p += A[i][i];
        s += A[i][1-i];
    }
    cout << p << " " << s;
    return 0;
}
