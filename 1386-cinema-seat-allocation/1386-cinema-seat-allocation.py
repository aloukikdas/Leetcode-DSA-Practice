class Solution(object):
    def maxNumberOfFamilies(self, n, reservedSeats):
        """
        :type n: int
        :type reservedSeats: List[List[int]]
        :rtype: int
        """
        row_blocks = collections.defaultdict(int)
        
        for row, seat in reservedSeats:
            if 2 <= seat <= 5:
                row_blocks[row] |= 1
            if 4 <= seat <= 7:
                row_blocks[row] |= 2
            if 6 <= seat <= 9:
                row_blocks[row] |= 4
        total_groups = 2 * n
        for blocked in row_blocks.values():
            total_groups -= 2
            if (blocked & 1) == 0 and (blocked & 4) == 0:
                total_groups += 2
            elif (blocked & 1) == 0 or (blocked & 2) == 0 or (blocked & 4) == 0:
                total_groups += 1
        return total_groups