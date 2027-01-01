# Problem: Segregate even and odd Elements in a Linked List
# Difficulty: Medium
# Link: https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/

class Solution:
    class ListNode:
        def __init__(self, val=0, next=None):
            self.val = val
            self.next = next

    def solve(self, head: ListNode) -> ListNode:
        if not head:
            return head

        odd_head = ListNode(0)
        even_head = ListNode(0)
        odd_tail = odd_head
        even_tail = even_head
        current = head

        while current:
            if current.val % 2 == 0:
                even_tail.next = current
                even_tail = even_tail.next
            else:
                odd_tail.next = current
                odd_tail = odd_tail.next
            current = current.next

        even_tail.next = None
        odd_tail.next = None

        even_head = even_head.next
        odd_head = odd_head.next

        if even_head:
            current = even_head
            while current.next:
                current = current.next
            current.next = odd_head
            return even_head
        else:
            return odd_head

########################################
# if __name__ == '__main__':
#     s = Solution()
#     # print(s.solve(inputs...))