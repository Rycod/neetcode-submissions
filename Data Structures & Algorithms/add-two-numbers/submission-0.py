# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        c = 0
        dummy = curr = ListNode()
        while l1 or l2:
            s = c
            c = 0
            if l1:
                s += (l1.val)
                l1 = l1.next
            if l2:
                s += (l2.val)
                l2 = l2.next
            if s > 9:
                c = s//10
                s %= 10
            curr.next = ListNode(s)
            curr = curr.next
        if c > 0:
            curr.next = ListNode(c)
        return dummy.next