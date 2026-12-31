class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diff = {}
        for i, n in enumerate(nums):
            diff[n] = i

        for i, n in enumerate(nums):
            x = diff.get(target - n)
            if x != None and x != i:
                return [i, x]