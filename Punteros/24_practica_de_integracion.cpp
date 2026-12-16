#include <iostream>
using namespace std;
void intercambiar(int *x, int *y) {
    int aux = *x;
    *x = *y;
    *y = aux;
}
int main() {
    int a, b;
    cin >> a >> b;
    intercambiar(&a, &b);
    cout << a << " " << b;
    return 0;
}
