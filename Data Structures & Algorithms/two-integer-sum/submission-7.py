class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diff = {}
        for i, n in enumerate(nums):
            diff[target - n] = i

        for i, n in enumerate(nums):
            x = diff.get(nums[i])
            if x != None:
                if i == x:
                    continue
                return [i, x]