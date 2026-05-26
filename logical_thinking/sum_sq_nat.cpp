#include <stdio.h>
#include <iostream>
using namespace std;
int main(){

    int n,m=0;
    if (!(cin >> n))
    return 0;
    for (int i=1; i<=n;i++){
        m=m+i*i;
    }
    cout << m << endl;
    return 0;
}
