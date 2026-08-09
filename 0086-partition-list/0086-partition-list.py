# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def partition(self, head, x):
        """
        :type head: Optional[ListNode]
        :type x: int
        :rtype: Optional[ListNode]
        """
        small_head=ListNode(0)
        large_head=ListNode(0)
        small_tail=small_head
        large_tail=large_head
        curr=head
        while curr:
            if curr.val<x:
                small_tail.next=curr
                small_tail=small_tail.next
            else:
                large_tail.next=curr
                large_tail=large_tail.next
            curr=curr.next
        large_tail.next=None
        small_tail.next=large_head.next
        return small_head.next