def read(n):
    if n==0:return
    print(n)
    read(n-1)
n=int(input())
read(n)