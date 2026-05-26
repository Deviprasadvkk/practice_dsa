# def main():
#     n=int(input("Enter a number: "))
#     m=int(input("Enter another number: "))
#     i=1;
#     div_1= []
#     div_2= []
#     while i<=int(n):
#         if n%i==0:
#             div_1.append(i)
#         i+=1
#     i=1
#     cm_ = []
#     while i<=int(m):
#         if m%i==0:
#             div_2.append(i)
#         i+=1
#     for i in range(len(div_1)):
#         for j in range(len(div_2)):
#             if div_1[i]==div_2[j]:
#                 cm_.append(div_1[i])
#     print("The common factors are: ",cm_[len(cm_)-1])
#     return None
# print(main())
                
        
# def main():
#      n=int(input("Enter a number: "))
#      m=int(input("Enter another number: "))
#      for i in range(min(n,m),0,-1):
#          if n%i==0 and m%i==0:
#              print("The GCD/HCF is: ",i)
#              break
#      return None
# print(main())

def main():
    n=int(input("Enter a number: "))
    m=int(input("Enter another number: "))
    while m > 0:
        n, m = m, n % m  # The "swap and remainder" line
    print("The GCD is:", n)
    return None
print(main())