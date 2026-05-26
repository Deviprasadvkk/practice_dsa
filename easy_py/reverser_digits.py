def main():
    n = int(input ("enter a number:"))
    i = j = 0
    m=n
    while m>0:
        m = m//10
        i+=1
    while n>0:
        k = n%10
        i = i-1
        j = j +k*10**(i)
        n = n//10
    return int(j)
print(main())

        