from typing import Optional


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False

def build_cycle_list(values, pos):
    if not values:
        return None
    nodes = [ListNode(v) for v in values]      # make all the boxes
    for i in range(len(nodes) - 1):            # link each box to the next
        nodes[i].next = nodes[i + 1]
    if pos != -1:                              # -1 means no cycle
        nodes[-1].next = nodes[pos]            # tail links back to index pos
    return nodes[0]

s = Solution()
print(s.hasCycle(build_cycle_list([3, 2, 0, -4], 1)))   # True
print(s.hasCycle(build_cycle_list([1, 2], 0)))          # True
print(s.hasCycle(build_cycle_list([1], -1)))            # False
print(s.hasCycle(build_cycle_list([1, 2, 3], -1)))      # False
print(s.hasCycle(build_cycle_list([], -1)))             # False