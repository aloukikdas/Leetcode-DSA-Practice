# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeKLists(self, lists):
        """
        :type lists: List[Optional[ListNode]]
        :rtype: Optional[ListNode]
        """
        if not lists:
            return None
        while len(lists)>1:
            round_result=[]
            for i in range(0,len(lists),2):
                l1=lists[i]
                if i+1<len(lists):
                    l2=lists[i+1]
                else:
                    l2=None
                round_result.append(self.mergeTwoLists(l1,l2))
            lists=round_result
        return lists[0]
    def mergeTwoLists(self,list1,list2):
        dummy=ListNode(0)
        curr=dummy
        while list1 is not None and list2 is not None:
            if list1.val<=list2.val:
                curr.next=list1
                list1=list1.next
            else:
                curr.next=list2
                list2=list2.next
            curr=curr.next
        if list1 is not None:
            curr.next=list1
        else:
            curr.next=list2
        return dummy.next