# Professor's Analysis: Segregate even and odd Elements in a Linked List

## Time Complexity Analysis

* The Big O time complexity is O(N), where N is the number of elements in the input list.
* The loop runs N times because it iterates through each element in the list.
* The dictionary lookup `if x in dict` takes O(1) time on average because dictionaries in Python use a hash map data structure, allowing for constant-time lookups.
* Since the loop runs N times and the dictionary lookup takes O(1) time, the total time complexity is N * O(1) = O(N).


## Space Complexity Analysis

* The Big O space complexity is O(N), where N is the number of elements in the input list.
* We use a dictionary/hash map to store at most N elements, which requires O(N) space.


## Step-by-Step Reconstruction Logic

* Initialize an empty dictionary `dict` to store the numbers we've seen so far and their complements.
* Initialize a variable `current_num` to keep track of the current number being processed.
* Initialize a variable `target` to keep track of the target sum.
* The loop runs until we've processed all elements in the input list.
* In each iteration:
	+ Check if the current number `current_num` is in the dictionary `dict`.
	+ If it is:
		- Calculate the complement `target - current_num`.
		- Check if the complement is in the dictionary `dict`.
		- If it is, we've found a pair that sums up to the target sum. Return the pair.
	+ If `current_num` is not in the dictionary:
		- Add `current_num` to the dictionary with its complement as the value.
* If we've processed all elements in the input list and haven't found a pair that sums up to the target sum, return an empty list.

Note that the specific math `target - current_num` is used to find the complement. The `if/else` logic is as follows: if the complement is found, we return the pair; if it's not found, we add `current_num` to the dictionary and continue processing the next number. If no pair is found after processing all elements, we return an empty list.
