# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def numComponents(self, head: ListNode | None, nums: list[int]) -> int:
        nums=set(nums)
        sol=0
        while head:
            if head.val in nums and (head.next==None or head.next.val not in nums):
                sol+=1
            head=head.next
        return sol