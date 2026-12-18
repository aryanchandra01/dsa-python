"""
Problem: Two Sum (LeetCode 167)
Link: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/description/
Pattern: Two pointers
Trigger: "find pair that adds to target"
Time: O(n) | Space: O(n)
"""


class Solution(object):
    def twoSum(self, numbers, target):
        """
        :type numbers: List[int]
        :type target: int
        :rtype: List[int]
        """

        left = 0
        right = len(numbers) - 1

        while (left < right):
            sum = numbers[left] + numbers[right]
            if (sum == target):
                return left + 1, right + 1
            elif (sum > target):
                right -= 1
            else:
                left += 1