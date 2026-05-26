def main():
    n =str(input("enter the large number: "))
    k = len(n)
    sum_odd = 0
    sum_even = 0
    for i in range(0,k,2):
        sum_even += int(n[i])
    for i in range(1,k,2):
        sum_odd += int(n[i])
    if (sum_odd-sum_even) % 11 == 0:
        print("the number is divisible by 11")
        return True
    else:
        print("the number is not divisible by 11")
        return False

if __name__ == "__main__":    main()