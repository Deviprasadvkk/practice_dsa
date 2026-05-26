def main():
    n =str(input("enter the large number: "))
    k = len(n)
    if k % 3 == 1:
        n = n + '0'
        n = n + '0'
        k = k +2
    elif k % 3 == 2:
        n = n + '0'
        k= k + 1
    print (n)
    three_div= []
    m = int (k/3)
    for i in range(k,0,-3):
        three_div.append(str(n[i-3])+str(n[i-2])+str(n[i-1]))
    for j in range (1,m,2):
        three_div[j] = int (three_div[j])*(-1)
    
    sum_triplets = 0

    for o in range(0,len(three_div)):
        sum_triplets += int(three_div[o])
    if sum_triplets % 13 == 0:
        print("the number is divisible by 13")
        return o
    return n
if __name__ == "__main__": 
    main()