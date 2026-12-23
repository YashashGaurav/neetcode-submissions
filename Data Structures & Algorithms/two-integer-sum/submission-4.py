class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        
        for i in range(len(nums)):
            j = len(nums) - 1
            while j > i:
                if target - nums[i] == nums[j]:
                    return [i, j]
                j -= 1
        