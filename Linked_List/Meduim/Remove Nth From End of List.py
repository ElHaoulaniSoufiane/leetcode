# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def lstsize(self, head):
        i = 0
        dummy = head
        while (dummy):
            dummy = dummy.next
            i += 1
        return i
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        res = self.lstsize(head) - n
        if res == 0:
            return head.next
        i = 0
        dummy = head
        while i < res - 1:
            head = head.next
            i += 1
        head.next = head.next.next
        return dummy
