class Solution:
    # T= n^2, S = 1
    def twoSum_0(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            j = len(nums) - 1
            while j > i:
                if target - nums[i] == nums[j]:
                    return [i, j]
                j -= 1
    
    # T = n, S = n
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        store = {}

        for i, val in enumerate(nums):
            if val not in store:
                store[val] = [i]
            else:
                store[val].append(i)
        
        for val in store.keys():
            if target - val in store.keys():
                if val == target - val:
                    if len(store[val]) == 2:
                        return sorted(store[val])
                    else:
                        continue
                else:
                    return sorted([store[val][0], store[target - val][0]])

                    

        