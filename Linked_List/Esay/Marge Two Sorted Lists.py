# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addback(self, head, new):
        if (not head):
            return ListNode(new.val)
        tmp = head
        while(tmp.next):
            tmp = tmp.next
        dummy = ListNode(new.val)
        tmp.next = dummy
        return head
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        new_head = None
        while(list1 and list2):
            if (list1.val > list2.val):
                new_head = self.addback(new_head, list2)
                list2 = list2.next
            else:
                new_head = self.addback(new_head, list1)
                list1 = list1.next
        while (list1):
            new_head = self.addback(new_head, list1)
            list1 = list1.next
        while (list2):
            new_head = self.addback(new_head, list2)
            list2 = list2.next
        return new_head