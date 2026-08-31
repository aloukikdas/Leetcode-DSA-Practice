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
    public int[] nodesBetweenCriticalPoints(ListNode head) {
        if (head == null || head.next == null || head.next.next == null) {
            return new int[]{-1, -1};
        }
        int minDist = Integer.MAX_VALUE;
        int firstCrit = -1;
        int prevCrit = -1;
        ListNode prev = head;
        ListNode curr = head.next;
        int idx = 1;
        while (curr.next != null) {
            ListNode nxt = curr.next;
            boolean isMax = curr.val > prev.val && curr.val > nxt.val;
            boolean isMin = curr.val < prev.val && curr.val < nxt.val;
            if (isMax || isMin) {
                if (firstCrit == -1) {
                    firstCrit = idx;
                } else {
                    minDist = Math.min(minDist, idx - prevCrit);
                }
                prevCrit = idx;
            }
            prev = curr;
            curr = nxt;
            idx++;
        }
        if (minDist == Integer.MAX_VALUE) {
            return new int[]{-1, -1};
        }
        return new int[]{minDist, prevCrit - firstCrit};
    }
}