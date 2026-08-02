class Solution(object):
    def stoneGame(self, piles):
        """
        :type piles: List[int]
        :rtype: bool
        """
        """
        memo={}
        def getdiff(left,right):
            if left==right:
                return piles[left]
            if (left,right) in memo:
                return memo[(left,right)]
            pick_left=piles[left]-getdiff(left+1,right)
            pick_right=piles[right]-getdiff(left,right-1)
            memo[(left,right)]=max(pick_left,pick_right)
            return memo[(left,right)]
        return getdiff(0,len(piles)-1)>0"""
        return True