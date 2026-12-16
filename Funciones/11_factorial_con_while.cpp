#include <iostream>
using namespace std;
long long factorial(int n) {
    long long f = 1;
    while (n > 1) {
        f *= n;
        n--;
    }
    return f;
}
int main() {
    int n;
    cin >> n;
    if (n<0 || n>20) return 1;
    cout << factorial(n);
    return 0;
}
