#include <stdio.h>
#include <iostream>
#include <algorithm>
using namespace std;

int main() 
{

    int n,m,j,k;
    cin >> n >> m;
    if (n%m == 0){
        cout << n << endl;
        return 0;
    }
    k = (n / m) * m;
    j = k + m;
    /*for (int i = 1; i <= m; i++){
        if ((n+i)%m == 0){
            j=n+i;
            cout << j << " ";
            break;
        }
    }
    for (int i = 1; i <= m; i++){
        if ((n-i)%m == 0){
            k=n-i;
            cout << k << " ";
            break;
        }
    }
        */
    cout << (j-n>n-k ? k : j) << endl;
    return 0;
}