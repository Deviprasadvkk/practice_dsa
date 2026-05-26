import math

def main():
    a =int(input("enter the base number: "))
    b = int(input("enter the large number: "))
    nu = pow((a),(b))
    k = int(input("enter which digit from the right you want to see: "))
    if k == 1:
        print (nu%10)
        return None
    for i in range(1,k,1):
        nu = nu//10
        if i == k-1:
            print (nu%10)
            return None
if __name__ == "__main__":
    main()