def main():
    n = int(input("Enter which number in the Fibonacci sequence you want: "))
    fibo = [0, 1]
    if n == 1 or n == 2:
        return fibo[n-1]
    for i in range(2, n):
        next_fibo = fibo[i-1] + fibo[i-2]
        fibo.append(next_fibo)
    return fibo[n-1]
if __name__ == "__main__":    print(main())
    