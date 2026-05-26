def main():
    n=int(input("Enter a number: "))
    fact = 1
    for i in range(n+1):
        if i == 0:
            fact = 1
        else:
            fact = fact * i
    return fact
print(main())