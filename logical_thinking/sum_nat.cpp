#include <stdio.h>
#include <iostream>
using namespace std;

int main(){

    int n, m=0;
    cin >> n;
    for(int i = 1; i <= n; i++){
        m += i;
    }
    int k = n*(n+1)/2;
    cout << m << '\n' << k << endl;
    return 0;
}