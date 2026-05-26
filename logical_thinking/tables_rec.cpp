#include <iostream>
using namespace std;

// printTable() prints table of number and takes
// 1 required value that is number of whose teble
// to be printed and an optional input i whose d
// efault value is 1
void printTable(int n, int i=1)
{
    if (i > 10)
        return;
    cout << n << " * " << i << " = " << n * i << endl;
    printTable(n, i+1);
}

int main()
{
  int n;
  cout << "input a numbedr";
  if (!(cin >> n))
    return 0;
  printTable(n);
  return 0;
}