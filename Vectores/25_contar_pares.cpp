#include <iostream>
using namespace std;
int main() {
    int A[4];
    for (int i=0; i<4; i++)
        cin >> A[i];
    int pares=0;
    for (int i=0; i<4; i++)
        if (A[i]%2 == 0) pares++;
    cout << pares;
    return 0;
}
