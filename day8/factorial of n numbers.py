def fact(i)->int:
    if i==1:return 1
    return i*fact(i-1)
n=int(input())
for i in range(1,n):
    print(fact(i))