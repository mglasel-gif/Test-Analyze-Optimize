# 🔍 Problem 1: Find Most Frequent Element
# Given a list of integers, return the value that appears most frequently.
# If there's a tie, return any of the most frequent.
#
# Example:
# Input: [1, 3, 2, 3, 4, 1, 3]
# Output: 3

def most_frequent(numbers):
    freq = {}
    for num in numbers:
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1
    max_freq = max(freq.values())
    for num, count in freq.items():
        if count == max_freq:
            return num

print(most_frequent([1, 3, 2, 3, 4, 1, 3]))
print(most_frequent([1, 3, 2, 3, 4, 1, 2]))

"""
Time and Space Analysis for problem 1:
- Best-case: O(n) must check all numbers once
- Worst-case: O(n) count all + find max
- Average-case: O(n)
- Space complexity: O(n) frequency dictionary
- Why this approach? Simple and effective for counting
- Could it be optimized? Not significantly, as we need to count all elements
"""

# 🔍 Problem 2: Remove Duplicates While Preserving Order
# Write a function that returns a list with duplicates removed but preserves order.
#
# Example:
# Input: [4, 5, 4, 6, 5, 7]
# Output: [4, 5, 6, 7]

def remove_duplicates(nums):
    seen = set()
    result = []
    for num in nums:
        if num not in seen:
            seen.add(num)
            result.append(num)
    return result

print(remove_duplicates([4, 5, 4, 6, 5, 7]))

"""
Time and Space Analysis for problem 2:
- Best-case: O(n) all unique
- Worst-case: O(n) all duplicates
- Average-case: O(n)
- Space complexity: O(n) storing seen elements
- Why this approach? Simple and effective for preserving order
- Could it be optimized? Not significantly, as we need to check all elements
"""


# 🔍 Problem 3: Return All Pairs That Sum to Target
# Write a function that returns all unique pairs of numbers in the list that sum to a target.
# Order of output does not matter. Assume input list has no duplicates.
#
# Example:
# Input: ([1, 2, 3, 4], target=5)
# Output: [(1, 4), (2, 3)]

def find_pairs(nums, target):
    seen = set()
    pairs = set()
    for num in nums:
        complement = target - num
        if complement in seen:
            pairs.add((min(num, complement), max(num, complement)))
        seen.add(num)
    return list(pairs)

print(find_pairs([1, 2, 3, 4], target=5))
print(find_pairs([2, 3, 4, 5], target=7))

"""
Time and Space Analysis for problem 3:
- Best-case: O(n) all pairs found easily
- Worst-case: O(n) no pairs found
- Average-case: O(n) depends on input
- Space complexity: O(n) storing seen elements
- Why this approach? Efficiently finds pairs in one pass
- Could it be optimized? Not significantly, as we need to check all elements
"""


# 🔍 Problem 4: Simulate List Resizing (Amortized Cost)
# Create a function that adds n elements to a list that has a fixed initial capacity.
# When the list reaches capacity, simulate doubling its size by creating a new list
# and copying all values over (simulate this with print statements).
#
# Example:
# add_n_items(6) → should print when resizing happens.

def add_n_items(n):
    capacity = 2
    size = 0
    arr = [None] * capacity
    
    for i in range(n):
        if size == capacity:
            capacity *= 2
            new_arr = [None] * capacity
            for j in range(size):
                new_arr[j] = arr[j]
            arr = new_arr
            print(f"Resized to capacity {capacity}")
        arr[size] = i
        size += 1

add_n_items(6)
add_n_items(9)
add_n_items(17)

"""
Time and Space Analysis for problem 4:
- When do resizes happen? When the size is bigger than or equal to capacity
- What is the worst-case for a single append? O(n) when resizing
- What is the amortized time per append overall? O(1)
- Space complexity: O(n) for the array
- Why does doubling reduce the cost overall? It spreads the cost of resizing over many appends
"""


# 🔍 Problem 5: Compute Running Totals
# Write a function that takes a list of numbers and returns a new list
# where each element is the sum of all elements up to that index.
#
# Example:
# Input: [1, 2, 3, 4]
# Output: [1, 3, 6, 10]
# Because: [1, 1+2, 1+2+3, 1+2+3+4]

def running_total(nums):
    total = 0
    result = []
    for num in nums:
        total += num
        result.append(total)
    return result

print(running_total([1, 2, 3, 4]))
print(running_total([1, 4, 6, 7, 12, 17]))

"""
Time and Space Analysis for problem 5:
- Best-case: O(n) must sum all elements
- Worst-case: O(n) must sum all elements
- Average-case: O(n) must sum all elements
- Space complexity: O(n) for the result array
- Why this approach? Simple and effective for computing running totals
- Could it be optimized? Not significantly, as we need to compute all totals
"""

# Problem 4 Refactor

def add_n_items(n):
    capacity = 2
    size = 0
    arr = [None] * capacity
    
    for i in range(n):
        if size == capacity:
            capacity *= 2
            arr = arr[:size] + [None] * (capacity - size)
            print(f"Resized to capacity {capacity}")
        
        arr[size] = i
        size += 1

add_n_items(6)
add_n_items(9)
add_n_items(17)

# Time: O(n) amortized per append (same for both)
# Space: O(n) (same, new list created when resizing)
# Refactored version is faster because it uses slicing to copy elements instead of a manual loop.