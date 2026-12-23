class Solution:
    def numberOfMatches(self, n: int) -> int:
        round=0
        while n>1:
            if n%2==0:
                round+=n//2
                n=n//2
            else:
                n=n-1
                round+=n//2
                n=n//2
                n=n+1
              
        return round 