def read(i,n):
    if n==0:return
    print(i)
    read(i+1,n-1)
n=int(input())
read(1,n)