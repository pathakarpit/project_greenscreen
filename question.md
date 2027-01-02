# Segregate even and odd Elements in a Linked List

**Difficulty:** Medium  
**Link:** [https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/](https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/)

---

## Problem Statement

**Title:** Separate Even and Odd Nodes in a Linked List

**Description:** 
Given a linked list containing integers, separate the even and odd nodes while maintaining their original order. If there are no even nodes, return the original linked list.

**Examples:**

1. Input: `0 -> 1 -> 4 -> 6 -> 9 -> 10 -> 11`
Output: `0 -> 4 -> 6 -> 10 -> 1 -> 9 -> 11`

2. Input: `1 -> 3 -> 5 -> 7 -> 9`
Output: `1 -> 3 -> 5 -> 7 -> 9` (no even nodes)

3. Input: `2 -> 4 -> 6 -> 8 -> 10`
Output: `2 -> 4 -> 6 -> 8 -> 10`

**Constraints:** 

- The linked list contains non-negative integers.
- The input list is not empty.
- The maximum number of nodes in the list is 10^5.
