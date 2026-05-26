#include <iostream>
using namespace std;

class Solution {
  public:
    static bool isEven(int n) {

        if (n < 1 || n > 10000) {
            cout << "Input should be between 1 and 1000";
            return false;
        }

        return !(n & 1);
    }
};

int main() {
    int n;

    cout << "Enter a number: ";
    cin >> n;

    if (Solution::isEven(n)) {
        cout << "\nTrue";
    }
    else {
        cout << "\nFalse";
    }

    return 0;
}
