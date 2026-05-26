def main():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    if (a%b == 0 or b%a == 0):
        print("LCM is ", max(a,b))
        return None
    j = 1
    for i in range(1,max(a,b)):
        j=i*max(a,b)
        if (j%(min(a,b)) == 0):
            print("LCM is ", j)
            break
    return None
if __name__ == "__main__":    main()