class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        dummy = ListNode()
        tail = dummy
        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        tail.next = list1 if list1 else list2
        return dummy.next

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
print(to_list(s.mergeTwoLists(build_list([1, 3, 5]), build_list([2, 4]))))     # [1, 2, 3, 4, 5]
print(to_list(s.mergeTwoLists(build_list([1, 2, 4]), build_list([1, 3, 4]))))  # [1, 1, 2, 3, 4, 4]
print(to_list(s.mergeTwoLists(build_list([]), build_list([0]))))               # [0]
print(to_list(s.mergeTwoLists(build_list([]), build_list([]))))                # []