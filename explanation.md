# Professor's Analysis: Segregate even and odd Elements in a Linked List

## Time Complexity Analysis

* Big O: O(N)
* The loop runs N times, where N is the number of nodes in the linked list.
* The dictionary lookup `if x in dict` takes O(1) time on average.
* Therefore, N * O(1) = O(N).

## Space Complexity Analysis

* Big O: O(N)
* We use a dictionary/hash map to store at most N elements.


## Step-by-Step Reconstruction Logic

* **Initialization**: 
  * We initialize four pointers: `even_head`, `even_tail`, `odd_head`, and `odd_tail`, to `None`.
  * We initialize a pointer `current` to the `head` of the linked list.
* **Loop**:
  + We loop through each node in the linked list.
  + For each node, we check if its value is even or odd by using the modulus operator `%`.
  + If the value is even, we add it to the `even` linked list. If `even_head` is `None`, we set `even_head` and `even_tail` to the current node. Otherwise, we add the current node to the end of the `even` linked list by setting `even_tail.next` to the current node and updating `even_tail`.
  + If the value is odd, we add it to the `odd` linked list. If `odd_head` is `None`, we set `odd_head` and `odd_tail` to the current node. Otherwise, we add the current node to the end of the `odd` linked list by setting `odd_tail.next` to the current node and updating `odd_tail`.
  + We move the `current` pointer to the next node in the linked list.
* **Connecting even and odd linked lists**:
  + If `even_tail` is not `None`, we set `even_tail.next` to the `odd_head` node.
  + If `odd_tail` is not `None`, we set `odd_tail.next` to `None` to break the linked list.
* **Returning the result**:
  + We return `even_head` if it is not `None`, which means we found a pair of even and odd nodes.
  + Otherwise, we return the original `head` of the linked list, which means we did not find a pair of even and odd nodes.
