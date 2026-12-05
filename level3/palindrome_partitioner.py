"""
Allowed functions: None
--------------------------------------------------------------------------------

Write a function that finds the minimum number of cuts needed
to partition a string so that every substring is a palindrome.

Your function must be declared as follows:

def palindrome_partitioner(s: str) -> int:

The function should:
- Find minimum cuts to make all parts palindromes
- Return the number of cuts needed (not the number of parts)
- Handle empty strings (return 0)
- Single characters are palindromes
- Case-sensitive palindrome checking

Examples:

Input: palindrome_partitioner("aab")
Output: 1
# Cut: "a|ab" -> "a" and "ab" (but "ab" is not palindrome)
# Cut: "aa|b" -> "aa" and "b" (both palindromes) - 1 cut

Input: palindrome_partitioner("aba")
Output: 0
# "aba" is already a palindrome - 0 cuts

Input: palindrome_partitioner("abcba")
Output: 0
# "abcba" is already a palindrome - 0 cuts

Input: palindrome_partitioner("abcd")
Output: 3
# "a|b|c|d" -> 3 cuts needed

Input: palindrome_partitioner("aabaa")
Output: 0
# "aabaa" is already a palindrome - 0 cuts needed

Input: palindrome_partitioner("abac")
Output: 1
# "aba|c" -> 1 cut needed ("aba" and "c" are palindromes)

Input: palindrome_partitioner("")
Output: 0
"""

# def is_palindrome(s: str) -> bool:
#     return s == s[::-1]


# def all_palindrome(s: str, cuts: list) -> bool:
#     # cuts の位置で s を切ったとき、全部のピースが回文なら True
#     start = 0
#     for c in cuts:
#         if not is_palindrome(s[start:c]):
#             return False
#         start = c
#     return is_palindrome(s[start:])     # 最後のピース


# def find(s: str, start: int, cuts: list, r: int) -> bool:
#     # 仕切りを r 個選ぶ組み合わせ (nCr) を全部試す
#     # 全部回文になる選び方が1つでもあれば True
#     if len(cuts) == r:
#         return all_palindrome(s, cuts)

#     for i in range(start, len(s)):
#         cuts.append(i)
#         if find(s, i + 1, cuts, r):
#             return True
#         cuts.pop()

#     return False


# def palindrome_partitioner(s: str) -> int:
#     if s == "":
#         return 0
#     r = 0
#     while r <= len(s) - 1:              # 仕切りの数を 0 から増やす
#         if find(s, 1, [], r):           # 見つかった時点でその数を返す
#             return r
#         r += 1
#     return len(s) - 1





def is_palindrome(s) -> bool:
    return s == s[::-1]

def all_palindrome(s, cuts) -> bool:
    start = 0
    for cut in cuts:
        if not is_palindrome(s[start:cut]):
            return False
        start = cut
    return is_palindrome(s[start:])

def find(s, start, cuts, r) -> bool:
    if len(cuts) == r:
        return all_palindrome(s, cuts)

    for i in range(start, len(s)):
        cuts.append(i)
        start = i + 1
        if find(s, start, cuts, r):
            return True
        cuts.pop()

    return False

def palindrome_partitioner(s: str) -> int:
    if s == "":
        return 0
    r = 0
    while r <= len(s) - 1:
        if find(s, 1, [], r):
            return r
        r += 1
    return len(s) - 1


if __name__ == "__main__":
    tests = [("aab", 1), ("aba", 0), ("abcba", 0), ("abcd", 3),
             ("aabaa", 0), ("abac", 1), ("", 0), ("abaab", 1)]
    for s, expected in tests:
        print(repr(s), palindrome_partitioner(s), "expected", expected)
