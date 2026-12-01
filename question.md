# Segregate even and odd Elements in a Linked List

**Difficulty:** Medium  
**Link:** [https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/](https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/)

---

## Problem Statement

**Title:** Separate Linked List into Even and Odd Parts

**Description:** Given the head of a linked list, separate it into two parts: even-indexed nodes and odd-indexed nodes. The even-indexed nodes should be sorted in ascending order, while the odd-indexed nodes should be sorted in descending order. Return the head of the modified linked list.

**Examples:**

1. Input: `head = 1 -> 2 -> 3 -> 4 -> 5`, Output: `even = 2 -> 4, odd = 1 -> 3 -> 5`
2. Input: `head = 2 -> 4 -> 6 -> 8 -> 10`, Output: `even = 2 -> 4 -> 6 -> 8 -> 10, odd = None`
3. Input: `head = 1 -> 3 -> 5 -> 7 -> 9`, Output: `even = None, odd = 1 -> 3 -> 5 -> 7 -> 9`

**Constraints:** 1 <= N <= 10^5, where N is the number of nodes in the linked list. The linked list may be empty. Each node's value is a positive integer.
