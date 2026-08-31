# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def nodesBetweenCriticalPoints(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: List[int]
        """
        if not head or not head.next or not head.next.next:
            return [-1, -1]
        min_dist = float('inf')
        first_crit = -1
        prev_crit = -1
        prev = head
        curr = head.next
        idx = 1 
        while curr.next:
            nxt = curr.next
            is_max = curr.val > prev.val and curr.val > nxt.val
            is_min = curr.val < prev.val and curr.val < nxt.val
            if is_max or is_min:
                if first_crit == -1:
                    first_crit = idx
                else:
                    min_dist = min(min_dist, idx - prev_crit)
                prev_crit = idx
            prev = curr
            curr = nxt
            idx += 1
        if min_dist == float('inf'):
            return [-1, -1]
        max_dist = prev_crit - first_crit
        return [min_dist, max_dist]