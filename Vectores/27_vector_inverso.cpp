#include <iostream>
using namespace std;
int main() {
    int A[4];
    for (int i=0; i<4; i++)
        cin >> A[i];
    for (int i=3; i>=0; i--)
        cout << A[i] << " ";
    return 0;
}
