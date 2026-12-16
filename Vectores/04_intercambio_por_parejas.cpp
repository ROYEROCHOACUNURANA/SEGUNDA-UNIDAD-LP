#include <iostream>
using namespace std;
int main() {
    int n, A[100];
    cin >> n;
    if (n<1 || n>100) return 1;
    for (int i=0; i<n; i++)
        cin >> A[i];
    for (int i=0; i+1<n; i+=2) {
        int aux = A[i];
        A[i] = A[i+1];
        A[i+1] = aux;
    }
    for (int i=0; i<n; i++)
        cout << A[i] << " ";
    return 0;
}
