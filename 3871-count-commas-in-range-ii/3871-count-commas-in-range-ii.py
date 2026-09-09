class Solution:
    def countCommas(self, n: int) -> int:
        comma=0
        step=1000
        while n>=step:
            comma+=n-step+1
            step*=1000
        return comma