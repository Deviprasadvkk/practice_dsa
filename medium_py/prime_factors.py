def main():
    prime_factors = []
    n = int(input("Enter the number :"))
    for i in range (2, int (n**0.5)+1):
        if n % i == 0:
            for j in range (2, i):
                if i % j == 0:
                    break
            else:
                prime_factors.append(i)
    print (prime_factors)
if __name__ == "__main__":    main()