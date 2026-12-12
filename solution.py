# Problem: Segregate even and odd Elements in a Linked List
# Difficulty: Medium
# Link: https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/

class Solution:
    def solve(self, head: ListNode) -> ListNode:
        even_head = even_tail = None
        odd_head = odd_tail = None
        current = head
        
        while current:
            if current.val % 2 == 0:
                if even_head is None:
                    even_head = even_tail = current
                else:
                    even_tail.next = current
                    even_tail = current
            else:
                if odd_head is None:
                    odd_head = odd_tail = current
                else:
                    odd_tail.next = current
                    odd_tail = current
            current = current.next
        
        if even_tail:
            even_tail.next = None
        if odd_tail:
            odd_tail.next = even_head
        else:
            even_head = None
        
        return odd_head if odd_head else even_head

########################################
# if __name__ == '__main__':
#     s = Solution()
#     # print(s.solve(inputs...))