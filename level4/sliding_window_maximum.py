"""
Allowed functions: None
--------------------------------------------------------------------------------

Write a function that finds the maximum element in
each sliding window of size k in an array.
Return a list of maximums for each window position.

Your function must be declared as follows:

def sliding_window_maximum(nums: list[int], k: int) -> list[int]:

The function should:
- Slide a window of size k through the array
- Find the maximum element in each window position
- Return a list of maximum values
- Handle edge cases (empty array, k <= 0, k > array length)
- Return empty list for invalid inputs

Examples:

Input: sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3)
Output: [3, 3, 5, 5, 6, 7]

Input: sliding_window_maximum([1, 2, 3, 4, 5], 2)
Output: [2, 3, 4, 5]

Input: sliding_window_maximum([5, 4, 3, 2, 1], 1)
Output: [5, 4, 3, 2, 1]

Input: sliding_window_maximum([1, 2, 3], 3)
Output: [3]

Input: sliding_window_maximum([1, 2, 3], 4)
Output: []

Input: sliding_window_maximum([], 2)
Output: []

Input: sliding_window_maximum([1, 2, 3], 0)
Output: []
"""

def ft_max(nums) -> int:
    if len(nums) == 0:
        return None

    result = nums[0]
    for num in nums:
        if result < num:
            result = num

    return result


def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
    if k <= 0 or k > len(nums):
        return []

    result = []
    for i in range(len(nums) - k + 1):
        # print(i)
        # print(nums[i:i+k])
        result.append(ft_max(nums[i:i+k]))

    return result



if __name__ == "__main__":
    tests = [
        ([1, 3, -1, -3, 5, 3, 6, 7], 3),
        ([1, 2, 3, 4, 5], 2),
        ([5, 4, 3, 2, 1], 1),
        ([1, 2, 3], 3),
        ([1, 2, 3], 4),
        ([], 2),
        ([1, 2, 3], 0)
    ]

    for a, b in tests:
        print(sliding_window_maximum(a, b))
