def main():
    n = int(input ("enter a number:"))
    sum_digits = 0
    j=10
    count = 0
    while n>0:
        sum_digits += n%j
        n = n//j
    return sum_digits
print(main())
