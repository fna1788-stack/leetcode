class Solution:
    def getNoZeroIntegers(self, n: int) -> list[int]:
        for b in range(1,n):
            a=n-b
            if "0" not in str(a) and "0" not in str(b):
                return (a,b)