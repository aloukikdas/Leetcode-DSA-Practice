class Solution(object):
    def removeCoveredIntervals(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: int
        """
        intervals.sort(key=lambda x:(x[0],-x[1]))
        removed=0
        Max_r=-1
        for l,r in intervals:
            if r<=Max_r:
                removed+=1
            else:
                Max_r=r
        return len(intervals)-removed