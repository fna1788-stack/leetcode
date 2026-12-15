class Solution:
    def alternateDigitSum(self, n: int) -> int:
        a=list(str(n))
        sum=0
        for i in range(len(a)):
            if i%2==0:
                 sum+=int(a[i])
            else:
                 sum-=int(a[i])
        return sum