# Segregate even and odd Elements in a Linked List

**Difficulty:** Medium  
**Link:** [https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/](https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/)

---

## Problem Statement

**Title:** Segregate even and odd nodes in a Linked List

**Description:** Given a singly linked list, rearrange the list in place so that all nodes containing even values appear before nodes containing odd values. Return the head of the modified linked list. Note: The relative order of the even nodes and the odd nodes should remain unchanged.

**Examples:**

1. Input: `8 -> 2 -> 4 -> 6 -> 17 -> 15 -> 9`
   Output: `8 -> 2 -> 4 -> 6 -> 17 -> 15 -> 9`
   Explanation: Since 8, 2, 4, and 6 are even, they appear first in the list, followed by the odd numbers 17, 15, and 9.

2. Input: `1 -> 3 -> 5 -> 7`
   Output: `1 -> 3 -> 5 -> 7`
   Explanation: There is no even number, so no modification is needed.

3. Input: `0 -> 1 -> 2 -> 3`
   Output: `0 -> 2 -> 1 -> 3`

**Constraints:** 
- The linked list can have at most `10^6` nodes.
- The data in the linked list is non-negative integers.
- The linked list is singly linked.

**Note:** The time complexity of the given solution is `O(n)` where `n` is the number of nodes in the linked list, and the space complexity is `O(1)` since we are modifying the linked list in place.
