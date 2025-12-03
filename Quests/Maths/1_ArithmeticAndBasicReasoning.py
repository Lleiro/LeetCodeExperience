import math
###
# Question_1
# https://leetcode.com/problems/can-make-arithmetic-progression-from-sequence/description/?envType=problem-list-v2&envId=maths-m1-arithmetic-basic-reasoning
# 0 ms - best result possible
# 17.98mb - beats 35%
###

def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
    sorted_arr = sorted(arr)
    difference = sorted_arr[1] - sorted_arr[0]
    for i in range(0, len(sorted_arr) - 1):
        if not (sorted_arr[i + 1] - sorted_arr[i] == difference):
            return False

    return True

###
# Question_2
# https://leetcode.com/problems/find-the-pivot-integer/?envType=problem-list-v2&envId=maths-m1-arithmetic-basic-reasoning
# 0 ms - best result possible
# 17.91mb - beats 17.22%
###

def pivotInteger(self, n: int) -> int:
    n_squared = n * n
    result = math.sqrt((n_squared + n) / 2)
    if result.is_integer():
        return int(result)
    return -1

###
# Question_2
# https://leetcode.com/problems/palindrome-number/?envType=problem-list-v2&envId=maths-m1-arithmetic-basic-reasoning
# 0 ms - best result possible
# 17.81mb - beats 39.15%
###
def isPalindrome(self, x: int) -> bool:
    return str(x) == str(x)[::-1]