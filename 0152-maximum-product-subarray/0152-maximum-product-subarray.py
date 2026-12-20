class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_prod = nums[0]
        min_prod = nums[0]
        result = nums[0]

        for num in nums[1:]:
            temp_max = max(num,num * max_prod , num * min_prod)
            temp_min = min(num , num *  max_prod ,num * min_prod)

            max_prod = temp_max
            min_prod = temp_min

            result = max(max_prod ,result)

        return result