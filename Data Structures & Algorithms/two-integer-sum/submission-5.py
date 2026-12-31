class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diff = {}
        for i in range(len(nums)):
            diff[target - nums[i]] = (nums[i], i)

        for i in range(len(nums)):
            x, y = diff.get(nums[i], (-10000001, -100000001))
            if x != -10000001:
                if i == y:
                    continue
                return [i, y]