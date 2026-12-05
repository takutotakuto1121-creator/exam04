"""
Write a function that finds the intersection of
multiple sorted lists.
Return a new list containing elements that appear in
ALL input lists, in sorted order.

Your function must be declared as follows:

def list_intersection_finder(lists: list[list[int]]) -> list[int]:

The function should:
- Return elements that appear in ALL lists
- Result should be sorted in ascending order
- Remove duplicates from the result
- Handle empty input or empty lists gracefully
- If any list is empty, the intersection is empty

Examples:

Input: list_intersection_finder([[1, 2, 3], [2, 3, 4], [2, 3, 5]])
Output: [2, 3]

Input: list_intersection_finder([[1, 2, 3, 4], [2, 4, 6, 8], [4, 8, 12]])
Output: [4]

Input: list_intersection_finder([[1, 2, 3], [4, 5, 6]])
Output: []

Input: list_intersection_finder([[1, 1, 2, 3], [1, 2, 2, 3], [1, 2, 3, 3]])
Output: [1, 2, 3]

Input: list_intersection_finder([])
Output: []

Input: list_intersection_finder([[1, 2, 3], []])
Output: []

Input: list_intersection_finder([[5]])
Output: [5]
"""

def list_intersection_finder(lists: list[list[int]]) -> list[int]:
    if len(lists) == 0:
        return []
    result = []
    for i in range(len(lists[0])):
        if lists[0][i] not in result:
            result.append(lists[0][i])

    # print(f"first: {result}")

    if len(lists) == 1:
        return result

    for part in lists[1:]:
        new_result = []
        for i, num in enumerate(result):
            if num in part:
                new_result.append(num)
            result = new_result

    return result


if __name__ == "__main__":
    tests = [
        ([[1, 2, 3], [2, 3, 4], [2, 3, 5]]),
        ([[1, 2, 3, 4], [2, 4, 6, 8], [4, 8, 12]]),
        ([[1, 2, 3], [4, 5, 6]]),
        ([[1, 1, 2, 3], [1, 2, 2, 3], [1, 2, 3, 3]]),
        ([]),
        ([[1, 2, 3], []]),
        ([[5]])
    ]

    for a in tests:
        print(list_intersection_finder(a))

    # a = [0, 1, 2, 3, 4]
    # print(a[0:])
    # print(a[2:])
    # print(a[:2])
