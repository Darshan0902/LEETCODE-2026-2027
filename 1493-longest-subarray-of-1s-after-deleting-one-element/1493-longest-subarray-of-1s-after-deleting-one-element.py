class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        curr_count = 0
        max_count= 0
        total_zeroes = 0
        l = 0
        r = 0
        while r < len(nums):
            if nums[r] == 0:
                total_zeroes+=1
            while total_zeroes > 1:
                if nums[l]== 0:
                    total_zeroes-=1
                l+=1
            curr_count = r - l
            max_count = max(curr_count,max_count)
            r+=1
        return max_count

