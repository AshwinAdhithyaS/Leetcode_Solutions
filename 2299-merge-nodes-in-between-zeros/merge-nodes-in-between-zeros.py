# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeNodes(self, head: ListNode | None) -> ListNode | None:
        dummy=ListNode(0)
        tail=dummy
        cur=head.next
        current_s=0
        while cur:
            if cur.val==0:
                tail.next=ListNode(current_s)
                tail=tail.next
                current_s=0
            else:
                current_s+=cur.val
            cur=cur.next
        return dummy.next