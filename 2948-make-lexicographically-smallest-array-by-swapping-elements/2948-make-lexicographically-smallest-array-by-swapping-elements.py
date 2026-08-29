class Solution(object):
    def lexicographicallySmallestArray(self, nums, limit):
        """
        :type nums: List[int]
        :type limit: int
        :rtype: List[int]
        """
        pairs = [(num, i) for i, num in enumerate(nums)]
        pairs.sort(key=lambda x: x[0])
        res = [0] * len(nums)
        n = len(pairs)
        i = 0
        while i < n:
            j = i + 1
            while j < n and pairs[j][0] - pairs[j - 1][0] <= limit:
                j += 1
            group_indices = [pairs[k][1] for k in range(i, j)]
            group_indices.sort()
            for k in range(len(group_indices)):
                original_idx = group_indices[k]
                number_to_place = pairs[i + k][0]
                res[original_idx] = number_to_place
            i = j
        return res