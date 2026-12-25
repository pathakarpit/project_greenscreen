# Problem: Segregate even and odd Elements in a Linked List
# Difficulty: Medium
# Link: https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/

class Solution:
    def solve(self, head: ListNode) -> ListNode:
        if not head or not head.next:
            return head

        odd_head = head
        even_head = head.next
        odd = odd_head
        even = even_head

        while even and even.next:
            odd.next = even.next
            odd = odd.next
            even.next = odd.next
            even = even.next

        odd.next = even_head
        return odd_head

########################################
# if __name__ == '__main__':
#     s = Solution()
#     # print(s.solve(inputs...))