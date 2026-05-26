def main():
    a = int(input("Enter first number: "))
    sum = 0
    for i in range(1, int (a/2 +1)):
        if (a%i == 0):
            sum = sum + i
    if sum == a:
        print(a, "is a perfect number")
    else:        print(a, "is not a perfect number")
    return None
if __name__ == "__main__":    main()