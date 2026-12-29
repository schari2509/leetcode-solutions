from __future__ import annotations


class ListNode:
    def __init__(self, val: int = 0, next: ListNode | None = None):
        self.val = val
        self.next = next


class Solution:

    # Time Complexity: O(L) where L is the number of nodes in the list (two-pass traversal).
    # Space Complexity: O(1) auxiliary space (in-place pointer manipulation).
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        length = 0
        ptr = head
        while ptr is not None:
            length += 1
            ptr = ptr.next

        i = 0
        ptr = head
        prev = None
        while ptr is not None and i < length - n:
            prev = ptr
            ptr = ptr.next
            i += 1

        if prev is not None:
            prev.next = ptr.next
        else:
            head = ptr.next

        return head


'''
One pass solution:

class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(0, head)
        fast = slow = dummy
        i = 0
        while fast is not None and i < n + 1:
            fast = fast.next
            i += 1

        while fast is not None:
            slow = slow.next
            fast = fast.next

        slow.next = slow.next.next
        return dummy.next
        

'''