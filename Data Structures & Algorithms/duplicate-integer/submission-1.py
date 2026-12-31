class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        x = set()
        for elt in nums:
            if elt in x:
                return True
            x.add(elt)
        return False