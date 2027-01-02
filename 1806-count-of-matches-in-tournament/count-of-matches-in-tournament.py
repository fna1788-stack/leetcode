class Solution:
    def numberOfMatches(self, n: int) -> int:
        match=0
        while n>1:
            if n%2==0:
                n=n//2
                match+=n
            else:
                n=n//2
                match+=n
                n=n+1
        return match
