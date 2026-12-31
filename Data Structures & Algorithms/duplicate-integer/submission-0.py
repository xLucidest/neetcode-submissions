class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        x = {}
        for elt in nums:
            if elt in x:
                return True
            x[elt] = 1
        return False