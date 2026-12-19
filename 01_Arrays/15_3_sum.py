"""
Problem: 3 Sum (LeetCode 15)
Link: https://leetcode.com/problems/3sum/description/
Pattern: Two pointers
Trigger: "find all 3-numbers pair that adds to target" "There should be no duplicates"
Time: O(n) | Space: O(n)
"""


class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        
        
        nums.sort()
        res = []
        n = len(nums)
        

        for i in range(n-2):
            if(i>0 and nums[i]==nums[i-1]):
                continue
            j = i + 1
            k = n - 1
            while(j < k):
                sum = nums[i] + nums[j] + nums[k]
                if sum == 0:
                    res.append([nums[i],nums[j],nums[k]])
                    while( j < k and nums[j] == nums[j + 1]):
                        j+=1
                    j+1
                    while( j < k and nums[k] == nums[k - 1]):
                        k-=1
                    k-=1
                elif sum > 0:
                    k-= 1
                else:
                    j+=1
        
        return res