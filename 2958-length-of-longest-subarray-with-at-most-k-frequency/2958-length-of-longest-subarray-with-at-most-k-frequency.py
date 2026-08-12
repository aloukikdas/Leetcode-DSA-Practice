class Solution(object):
    def maxSubarrayLength(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        freq = {}
        left = 0
        max_len = 0
        for right in range(len(nums)):
            curr = nums[right]
            freq[curr] = freq.get(curr, 0) + 1
            while freq[curr] > k:
                left_num = nums[left]
                freq[left_num] -= 1
                left += 1
            window_size = right - left + 1
            if window_size > max_len:
                max_len = window_size
        return max_len