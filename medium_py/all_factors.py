def main():
    n = int(input("enter the number: "))
    factors = [1,]
    for i in range(2, int(n/2)+1):
        if n % i == 0:
            factors.append(i)
    factors.append(n)
    print(factors)
if __name__ == "__main__":
    main()
    