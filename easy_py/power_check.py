def main():
    n = int(input ("enter a number:"))
    
    for i in range(2,int(n/2) + 1):

        if (n%i == 0):
            #print (n, "is divisible by " , i)
            k=1
            while (n == i**k or k<n/2):
                if (n == i**k):
                    print (n, "is a power of ", i, "with value", k)
                    return k
            #print (k,"stil not there \t", n )
                k += 1
    return False
    print (n, "is not divisible by any number between 2 and ", n-1)
print (main())