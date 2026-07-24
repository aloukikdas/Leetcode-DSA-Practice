class Solution(object):
    def uniqueXorTriplets(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        unique=list(set(nums))
        pair_xor={a^b for a in unique for b in unique}
        triplet_xor={p^c for p in pair_xor for c in unique}
        return len(triplet_xor)