class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow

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
print(s.middleNode(build_list([1, 2, 3, 4, 5])).val)           # 3
print(to_list(s.middleNode(build_list([1, 2, 3, 4, 5]))))      # [3, 4, 5]
print(to_list(s.middleNode(build_list([1, 2, 3, 4, 5, 6]))))   # [4, 5, 6]
print(to_list(s.middleNode(build_list([7]))))                  # [7]
print(s.middleNode(build_list([])))                            # None