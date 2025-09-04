def read(n)->int:
    if n==0:return 0
    return n+read(n-1)
n=int(input())
print(n*(n+1)/2)
print("by recursion",read(n))
