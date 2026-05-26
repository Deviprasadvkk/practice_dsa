def main():
    n = int(input ("enter a prime number:"))
    n = abs(n)
    if n < 2 or n == 2:
        return False
    for i in range(2, int(n/2) + 1):
        if n % i == 0:
            print(i)
            return False
    return True
print(main())