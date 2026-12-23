class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()

        for num in nums:
            if num not in seen:
                seen = set([num]).union(seen)
            else:
                return True
        
        return False