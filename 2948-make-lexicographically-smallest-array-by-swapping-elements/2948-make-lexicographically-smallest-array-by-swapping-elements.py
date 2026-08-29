class Solution(object):
    def lexicographicallySmallestArray(self, nums, limit):
        """
        :type nums: List[int]
        :type limit: int
        :rtype: List[int]
        """
        pairs = [(num, i) for i, num in enumerate(nums)]
        
        # Sort based on the numbers
        pairs.sort(key=lambda x: x[0])
        
        res = [0] * len(nums)
        n = len(pairs)
        i = 0
        
        # Process the array in contiguous groups
        while i < n:
            j = i + 1
            
            # Keep expanding the current group as long as the gap is within the limit
            while j < n and pairs[j][0] - pairs[j - 1][0] <= limit:
                j += 1
                
            # Grab all the original indices for this specific group and sort them
            group_indices = [pairs[k][1] for k in range(i, j)]
            group_indices.sort()
            
            # Place the sorted numbers into the earliest available sorted indices
            for k in range(len(group_indices)):
                original_idx = group_indices[k]
                number_to_place = pairs[i + k][0]
                res[original_idx] = number_to_place
                
            # Jump to the start of the next group
            i = j
            
        return res