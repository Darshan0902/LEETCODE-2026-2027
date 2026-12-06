class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        l = 0
        r = 0
        curr_count = 0
        max_count=0
        while r < len(nums):
            if nums[r] == 0:
                curr_count+=1
            while curr_count > k:
                if nums[l] == 0:
                    curr_count -= 1
                l+=1
            r+=1
            max_count = max(r-l , max_count)
        return max_count