#include <iostream>
using namespace std;
double potencia(double base, int exp) {
    double r = 1;
    for (int i=0; i<exp; i++)
        r *= base;
    return r;
}
int main() {
    double base;
    int exp;
    cin >> base >> exp;
    if (exp < 0) return 1;
    cout << potencia(base, exp);
    return 0;
}
