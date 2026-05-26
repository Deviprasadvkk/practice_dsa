def s_o_d(n):
    sum = 0
    while n > 0:
        sum += n % 10
        n //= 10
    if sum >= 10:
        sum = s_o_d(sum)
    return sum

def loop(n):
    sum_digits = s_o_d(n)
    print("root is ",sum_digits)
    return sum_digits

def main():
    n = abs(int(input("Enter a number: ")))
    if n == 0:
        return 0
    root = loop(n)
    return root

print(main())