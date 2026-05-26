def factorial(m):
    if m == 0 or m == 1:
        return 1
    result = 1
    for i in range(2, m + 1):
        result *= i
    return result

def main():
    n = int(input("Enter the total number of items: "))
    r = int(input("Enter the number of items to choose: "))
    if r > n:
        return "Error: r cannot be greater than n."
    if r == 0 or r == n:
        return "1"
    if r == 1:
        return str(n)
    # Calculate n! / (r! * (n-r)!)
    n_or = factorial(n)
    r_or = factorial(r)
    n_r_or = factorial(n - r)
    return str(n_or // (r_or * n_r_or))
if __name__ == "__main__":    print(main())