def main():
    n = int(input("Enter a number: "))
    if n < 0:
        print("Negative numbers are not allowed.")
        return
    count_ = []
    for i in range(n+1):
        count_.append(0)
    print(count_)
    for i in range(2, n+1):
        for j in range(2, i):
            if (i%j == 0):
                count_[i] += 1
    print(count_)
    for i in range(len(count_)):
        if count_[i] == 1:
            print(i)
    #return print(n, "is not exactly divisible by 3 numbers")
    return print("The numbers that are exactly divisible by 3 numbers are above")
if __name__ == "__main__":    main()

# def is_prime(num):
#     """Helper function to check if a number is prime in O(sqrt(num)) time."""
#     if num < 2:
#         return False
#     # Check divisors up to the square root of the number
#     for i in range(2, int(num**0.5) + 1):
#         if num % i == 0:
#             return False
#     return True
#
# def main():
#     n = int(input("Enter a number: "))
#     if n < 0:
#         print("Negative numbers are not allowed.")
#         return
#
#     print(f"\nNumbers between 1 and {n} with exactly 3 divisors:")
#
#     # We only need to check numbers whose squares do not exceed n
#     p = 2
#     while p * p <= n:
#         if is_prime(p):
#             print(p * p)
#         p += 1
#
#     print("\nThe numbers that are exactly divisible by 3 numbers are above")
#
# if __name__ == "__main__":
#     main()