# Professor's Analysis: Segregate even and odd Elements in a Linked List

```
## Time Complexity Analysis
* Big O: O(N)
* The loop runs N times, where N is the number of nodes in the linked list.
* Inside the loop, we have a dictionary lookup `if x in dict` (which is not present in this code, but it's a common pattern) that takes O(1) time on average.
* Therefore, N * O(1) = O(N).

## Space Complexity Analysis
* Big O: O(N)
* We use a dictionary/hash map to store at most N elements (in this case, we're not using a dictionary, but we're using multiple variables to keep track of the even and odd nodes, which takes O(N) space).

## Step-by-Step Reconstruction Logic
* We initialize the following variables:
	+ `even_head` and `even_tail` to keep track of the even nodes
	+ `odd_head` and `odd_tail` to keep track of the odd nodes
	+ `current` to keep track of the current node
* The condition for the loop is `while current:`, which runs until we reach the end of the linked list.
* Inside the loop, we check if the current node's value is even using `current.val % 2 == 0`. If it is:
	+ If `even_head` is `None`, we set `even_head` to the current node and `even_tail` to the current node.
	+ Otherwise, we set `even_tail.next` to the current node and `even_tail` to the current node.
* If the current node's value is odd:
	+ If `odd_head` is `None`, we set `odd_head` to the current node and `odd_tail` to the current node.
	+ Otherwise, we set `odd_tail.next` to the current node and `odd_tail` to the current node.
* After the loop, we check if there are any even nodes:
	+ If there are, we set `even_tail.next` to `odd_head`.
* We also set `odd_tail.next` to `None`.
* Finally, we return `even_head` if there are any even nodes, or `odd_head` otherwise.
```
