import numpy as np
def main():
    n = int(input("Enter the number of rows for Pascal's Triangle: "))
    if n<=0:
        return "Error: Number of rows must be a positive integer."
    tri_ = np.zeros((n,n))
    for i in range(0,n):
        
        for j in range(0,n+1):
            tri_[i][0] =1
            tri_[i][i] =1
            if j>0 and j<i:
                tri_[i][j] = tri_[i-1][j-1] + tri_[i-1][j]
        
    for i in range(0,n):
        print (" "*(n-i), end="")
        for j in range(0,n):
            if tri_[i][j] != 0:
                print(int(tri_[i][j]), end=" ")
            else :
                print (end=' ')
        print (" "*(n-i), end="")
        print()

            
if __name__ == "__main__":
    print(main())
        
