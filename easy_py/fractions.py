
def LCM(a, b):

    if (a%b == 0 or b%a == 0):
        print("LCM is ", max(a,b))
        return max(a,b)
    j = 1
    for i in range(1,max(a,b)):
        j=i*max(a,b)
        if (j%(min(a,b)) == 0):
            print("LCM is ", j)
            break
    return j


def gcd(n,m):
    while m > 0:
        n, m = m, n % m  # The "swap and remainder" line
    print("The GCD is:", n)
    return n

def main():
    fract_1 = []
    fract_2 = []
    for i in range (0,2):
        fract_1.append(int(input("Enter")))
    for i in range (0,2):
        fract_2.append(int(input("Enter")))
    lcm = LCM(fract_1[1], fract_2[1])
    fract_1[0] = fract_1[0] * lcm//fract_1[1]
    fract_2[0] = fract_2[0] * lcm//fract_2[1]
    fract_1[1] = fract_2[1] = lcm
    fract_sum = [fract_1[0] + fract_2[0], lcm]
    common_divisor = gcd(fract_sum[0], fract_sum[1])
    print("Sum of the fractions is ", fract_sum[0]//common_divisor, "/", fract_sum[1]//common_divisor)
    return None
if __name__ == "__main__":    main()




