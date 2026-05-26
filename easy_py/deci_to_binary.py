def main():
    num = int(input("Enter a decimal number: "))
    i = 0
    while (num >= 2**i):
        i += 1
    #print("the value of i is ", i)
    #num = num - 2**(i-1)
    #print("the value of num is \t ", num)
    for j in range(i-1, -1, -1):
        if num >= 2**j:
            print("1", end="")
            num = num - 2**j
        else:
            print("0", end="")

    return None
if __name__ == "__main__":    main()