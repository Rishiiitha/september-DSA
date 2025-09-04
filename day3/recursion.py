def read(n:int):
    if n==0:return
    print("hello")
    read(n-1)
n=int(input())
read(n)

class Solution:
    def read(self,n:int)->bool:
        if n==3:return True
        if n<3:return False
        return self.read(n/3)
    def isPowerOfThree(self, n: int) -> bool:
        if n==1:return True
        return self.read(n)
print(Solution().isPowerOfThree(n))