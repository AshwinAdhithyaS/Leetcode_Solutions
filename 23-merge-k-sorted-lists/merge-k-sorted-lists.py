# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        values=[]
        for head in lists:
            cur=head
            while cur:
                values.append(cur.val)
                cur=cur.next

        values.sort()
        dummy=ListNode(0)
        tail=dummy
        for v in values:
            tail.next=ListNode(v)
            tail=tail.next
        return dummy.next