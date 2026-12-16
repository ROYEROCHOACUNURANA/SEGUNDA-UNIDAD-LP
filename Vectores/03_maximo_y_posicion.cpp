#include <iostream>
using namespace std;
int main() {
    int A[4];
    for (int i=0; i<4; i++)
        cin >> A[i];
    int pos = 0;
    for (int i=1; i<4; i++) {
        if (A[i] > A[pos])
            pos = i;
    }
    cout << A[pos] << " " << pos;
    return 0;
}
