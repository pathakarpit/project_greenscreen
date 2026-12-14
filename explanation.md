# Professor's Analysis: Segregate even and odd Elements in a Linked List

```
class Solution:
    class ListNode:
        def __init__(self, val=0, next=None):
            self.val = val
            self.next = next

    def solve(self, head):
        # Initialize variables
        even_head = ListNode(0)
        odd_head = ListNode(0)
        even_tail = even_head
        odd_tail = odd_head
        current = head

        # Loop through the linked list
        while current:
            # Check if the current node is even or odd
            if current.val % 2 == 0:
                # If even, update even_tail and move on
                even_tail.next = current
                even_tail = even_tail.next
            else:
                # If odd, update odd_tail and move on
                odd_tail.next = current
                odd_tail = odd_tail.next
            # Move on to the next node
            current = current.next

        # Update the even_tail and odd_tail to point to the odd and even lists respectively
        even_tail.next = odd_head.next
        odd_tail.next = None

        # Return the even_head.next as the result
        return even_head.next
```
