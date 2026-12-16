#include <iostream>
using namespace std;
int main() {
    int A[4];
    for (int i=0; i<4; i++)
        cin >> A[i];
    int pos=-1;
    for (int i=0; i<4; i++)
        if (A[i]==2) {
            pos=i;
            break;
        }
    cout << pos;
    return 0;
}
