# Problem: Segregate even and odd Elements in a Linked List
# Difficulty: Medium
# Link: https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/

class Solution:
    class ListNode:
        def __init__(self, value=0, next=None):
            self.value = value
            self.next = next

    def solve(self, head):
        if not head:
            return head

        even_head = None
        odd_head = None
        even_tail = None
        odd_tail = None

        current = head
        while current:
            if current.value % 2 == 0:
                if not even_head:
                    even_head = current
                    even_tail = even_head
                else:
                    even_tail.next = current
                    even_tail = even_tail.next
            else:
                if not odd_head:
                    odd_head = current
                    odd_tail = odd_head
                else:
                    odd_tail.next = current
                    odd_tail = odd_tail.next
            current = current.next

        if even_tail:
            even_tail.next = odd_head
        if odd_tail:
            odd_tail.next = None

        if even_head:
            return even_head
        else:
            return odd_head

########################################
# if __name__ == '__main__':
#     s = Solution()
#     # print(s.solve(inputs...))