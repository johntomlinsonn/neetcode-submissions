class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        # {What it needs: index of it}
        for i in range(len(nums)):
            val = nums[i]
            if (val in d.keys()):
                return [d[val], i]
            else:
                d[target - val] = i
        