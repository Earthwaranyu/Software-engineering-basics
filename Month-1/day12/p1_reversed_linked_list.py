# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
         self.val = val
         self.next = next

class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev = None
        curr = head
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev

def build_list(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def to_list(head):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    return values

s = Solution()
print(to_list(s.reverseList(build_list([1, 2, 3]))))        # [3, 2, 1]
print(to_list(s.reverseList(build_list([1, 2, 3, 4, 5]))))  # [5, 4, 3, 2, 1]
print(to_list(s.reverseList(build_list([7]))))              # [7]
print(to_list(s.reverseList(build_list([]))))               # []