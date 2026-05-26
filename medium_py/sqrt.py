def main():
    n = int(input("Enter a number: "))
    hi = n
    lo = 1
    res = 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if mid * mid <= n:
            res = mid 
            lo = mid + 1
        else:
            hi = mid - 1
    return res

print(main())


