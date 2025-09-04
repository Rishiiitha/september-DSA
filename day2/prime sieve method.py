n=int(input())
if n>2:
    isprime=[True]*n
    isprime[0]=isprime[1]=False
    for i in range(2,int(n**0.5)+1):
        if isprime[i]:
            isprime[i*i:n:i]=[False]*((n-1-i*i)//i+1)
    print(sum(isprime))
else:print(0)