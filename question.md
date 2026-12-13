# Segregate even and odd Elements in a Linked List

**Difficulty:** Medium  
**Link:** [https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/](https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/)

---

## Problem Statement

**Title:** Separate Even and Odd Nodes in a Linked List

**Description:** Given a linked list, separate even and odd nodes while maintaining their original order. Create a new list to store the even nodes and append the remaining odd nodes to it.

**Examples:**

* Example 1:
  - Input: 0->1->4->6->9->10->11
  - Output: 4->6->10->0->1->9->11
* Example 2:
  - Input: 2->3->5->7->8->10
  - Output: 2->8->10->3->5->7
* Example 3:
  - Input: 1->3->5->7->9
  - Output: 1->3->5->7->9 (no even nodes)

**Constraints:** 
- The linked list can contain nodes with values ranging from 0 to 10^5.
- The number of nodes in the linked list is less than or equal to 10^5.
- The input linked list is non-empty.
