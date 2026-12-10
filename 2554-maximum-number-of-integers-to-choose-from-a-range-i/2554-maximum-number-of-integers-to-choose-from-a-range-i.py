class Solution:
    def maxCount(self, banned: list[int], n: int, maxSum: int) -> int:
        banned=set(banned)
        c=0
        s=0
        for i in range(1,n+1):
            if i not in banned:
                if s+i<=maxSum:
                    s+=i
                    c+=1
                    
        return c
            
