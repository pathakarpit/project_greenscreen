# Professor's Analysis: Segregate even and odd Elements in a Linked List

The final answer is: 

## Time Complexity Analysis

### Big O
O(N)

### Explanation
The loop runs N times, where N is the number of nodes in the linked list. Inside the loop, there is a dictionary lookup `if current.val % 2 == 0` which takes O(1) time on average. Therefore, the total time complexity is N * O(1) = O(N).

## Space Complexity Analysis

### Big O
O(N)

### Explanation
We use a dictionary/hash map to store at most N elements (the nodes in the linked list). Therefore, the space complexity is O(N).

## Step-by-Step Reconstruction Logic

### Variables Initialized

* `even_head` and `odd_head` are initialized as dummy nodes to serve as the head of the even and odd linked lists, respectively.
* `even_tail` and `odd_tail` are initialized as the tail of the even and odd linked lists, respectively.
* `current` is initialized as the head of the input linked list.

### Loop Condition

* The loop continues as long as `current` is not `None`.

### Math Used to Find Complement

* Inside the loop, we use the modulo operator (`%`) to check if the value of the current node is even or odd.

### If/Else Logic

* If the value of the current node is even, we add it to the even linked list.
* If the value of the current node is odd, we add it to the odd linked list.

### Specific Steps

* Here are the specific steps:
	+ Initialize `even_head` and `odd_head` as dummy nodes.
	+ Initialize `even_tail` and `odd_tail` as the tail of the even and odd linked lists, respectively.
	+ Initialize `current` as the head of the input linked list.
	+ Loop until `current` is `None`.
		- If `current.val % 2 == 0`, add `current` to the even linked list.
		- Else, add `current` to the odd linked list.
	+ After the loop, connect the tail of the even linked list to the head of the odd linked list.
	+ Set the next pointer of the tail of the odd linked list to `None`.
	+ Return the next node of `even_head`, which is the head of the merged linked list.

### Return Statement

* If no pair is found, the function will return the original linked list.
