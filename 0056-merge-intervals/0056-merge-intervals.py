class Solution(object):
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        intervals.sort(key=lambda x:x[0])
        m=[]
        for i in intervals:
            if not m or i[0]>m[-1][1]:
                m.append(i)
            else:
                m[-1][1]=max(m[-1][1],i[1])
        return m