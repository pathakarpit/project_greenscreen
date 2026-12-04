# Segregate even and odd Elements in a Linked List

**Difficulty:** Medium  
**Link:** [https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/](https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/)

---

## Problem Statement

### Title:
Segregate Even and Odd Elements in a Linked List


### Description:
To segregate even and odd elements in a linked list, we can separate the even and odd elements into two different lists, then merge them in the order of even -> odd. We can achieve this by using a two-pointer approach, where we traverse the linked list and separate the even and odd elements into two different lists. After that, we can merge the even and odd lists to get the final result.


### Examples:
1. Input: Linked List: 2 -> 4 -> 6 -> 7 -> 9
   Output: Even List: 2 -> 4 -> 6, Odd List: 7 -> 9


2. Input: Linked List: 1 -> 3 -> 5 -> 2 -> 4
   Output: Even List: 2 -> 4, Odd List: 1 -> 3 -> 5


3. Input: Linked List: 10 -> 12 -> 15 -> 8 -> 20
   Output: Even List: 10 -> 12 -> 8 -> 20, Odd List: 15


### Constraints:
1 <= N <= 10^5 (where N is the number of nodes in the linked list)
