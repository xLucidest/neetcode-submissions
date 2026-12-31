class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diff = {}
        for i in range(len(nums)):
            diff[target - nums[i]] = i

        for i in range(len(nums)):
            x = diff.get(nums[i])
            if x != None:
                if i == x:
                    continue
                return [i, x]