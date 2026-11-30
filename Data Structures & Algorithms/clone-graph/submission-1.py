"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

#HAHAHA IMAGINE NOT BEATING 39% 

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        mp = {}
        if not node:
            return None
        q = deque()
        q.append(node)
        mp[node] = Node(node.val)
        while q:
            curr = q.popleft()
            for n in curr.neighbors:
                if n not in mp:
                    q.append(n)
                    mp[n] = Node(n.val)
                mp[curr].neighbors.append(mp[n])
                
        return(mp[node])
            

                
