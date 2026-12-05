class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        l=0
        curr_sum  = sum(nums[:k])
        max_sum = curr_sum
        while l+k < len(nums):
            curr_sum += nums[l+k] - nums[l]
            l+=1
            max_sum = max(curr_sum,max_sum)
        return max_sum / k