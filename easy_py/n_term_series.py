def main():
    n = int(input("Enter which number in the sequence you want: "))
    fibo = []
    for i in range(0, n):
        if i == 0:
            fibo.append(1)
        else:
            fibo.append(i + 1 + fibo[i-1])
    print(fibo)
    return fibo[n-1]
if __name__ == "__main__":    print(main())
    