"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        seen = {}
        curr = head
        dummy = tmp = Node(head.val)
        seen[curr] = dummy
        while curr:
            if curr in seen:
                tmp = seen[curr]
            else:
                tmp = Node(curr.val)
                seen[curr] = tmp
            if curr.next:
                if curr.next in seen:
                    tmp.next = seen[curr.next]
                else:
                    tmp.next = Node(curr.next.val)
                    seen[curr.next] = tmp.next
            if curr.random:
                if curr.random in seen:
                    tmp.random = seen[curr.random]
                else:
                    tmp.random = Node(curr.random.val)
                    seen[curr.random] = tmp.random
            tmp = tmp.next
            curr = curr.next

        return dummy
            
            