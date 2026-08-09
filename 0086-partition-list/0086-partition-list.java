/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */
class Solution {
    public ListNode partition(ListNode head, int x) {
        ListNode sh=new ListNode(0);
        ListNode lh=new ListNode(0);
        ListNode st=sh;
        ListNode lt=lh;
        ListNode curr=head;
        while (curr!=null){
            if (curr.val<x){
                st.next=curr;
                st=st.next;
            }
            else{
                lt.next=curr;
                lt=lt.next;
            }
            curr=curr.next;
        }
        lt.next=null;
        st.next=lh.next;
        return sh.next;
    }
}