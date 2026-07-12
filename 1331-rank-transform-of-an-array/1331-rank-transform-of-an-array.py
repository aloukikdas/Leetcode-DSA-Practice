class Solution(object):
    def arrayRankTransform(self, arr):
        """
        :type arr: List[int]
        :rtype: List[int]
        """
        sorted_arr=sorted(list(set(arr)))
        rank_map={}
        curr_rank=1
        for num in sorted_arr:
            rank_map[num]=curr_rank
            curr_rank+=1
        ans=[]
        for item in arr:
            ans.append(rank_map[item])
        return ans