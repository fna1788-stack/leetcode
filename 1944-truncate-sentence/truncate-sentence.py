class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
       a=s.split()
       b=[] 
       for i in range(k):
        b.append(a[i])
       return " ".join(b)